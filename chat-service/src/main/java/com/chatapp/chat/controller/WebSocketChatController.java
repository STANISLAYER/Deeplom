package com.chatapp.chat.controller;

import com.chatapp.chat.dto.ChatMessageDto;
import com.chatapp.chat.kafka.KafkaProducerService;
import com.chatapp.chat.kafka.MessageEvent;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.messaging.handler.annotation.DestinationVariable;
import org.springframework.messaging.handler.annotation.MessageMapping;
import org.springframework.messaging.handler.annotation.Payload;
import org.springframework.messaging.simp.SimpMessagingTemplate;
import org.springframework.stereotype.Controller;

import java.time.LocalDateTime;

@Controller
@RequiredArgsConstructor
@Slf4j
public class WebSocketChatController {

    private final SimpMessagingTemplate messagingTemplate;
    private final KafkaProducerService kafkaProducerService;

    @MessageMapping("/chat/{chatRoomId}")
    public void sendMessage(@DestinationVariable Long chatRoomId,
                            @Payload ChatMessageDto message) {
        message.setChatRoomId(chatRoomId);
        message.setTimestamp(LocalDateTime.now());

        log.info("Сообщение в чат {}: от пользователя {}",
                chatRoomId, message.getSenderUsername());

        // Отправляем сообщение подписчикам через WebSocket (синхронно, в реальном времени)
        messagingTemplate.convertAndSend("/topic/chat/" + chatRoomId, message);

        // Отправляем событие в Kafka для асинхронной обработки
        // (сохранение в БД через Message Service, уведомления через Notification Service)
        MessageEvent event = MessageEvent.builder()
                .chatRoomId(chatRoomId)
                .senderId(message.getSenderId())
                .senderUsername(message.getSenderUsername())
                .content(message.getContent())
                .messageType(message.getMessageType() != null ? message.getMessageType() : "TEXT")
                .fileUrl(message.getFileUrl())
                .timestamp(message.getTimestamp())
                .build();

        kafkaProducerService.sendMessageEvent(event);
    }
}
