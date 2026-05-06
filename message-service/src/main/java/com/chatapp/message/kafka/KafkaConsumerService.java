package com.chatapp.message.kafka;

import com.chatapp.message.model.Message;
import com.chatapp.message.repository.MessageRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
@Slf4j
public class KafkaConsumerService {

    private final MessageRepository messageRepository;

    @KafkaListener(topics = "chat-messages", groupId = "message-service-v3")
    public void consumeMessage(MessageEvent event) {
        log.info("Получено сообщение из Kafka: chatRoomId={}, senderId={}",
                event.getChatRoomId(), event.getSenderId());

        Message message = Message.builder()
                .chatRoomId(event.getChatRoomId())
                .senderId(event.getSenderId())
                .senderUsername(event.getSenderUsername())
                .content(event.getContent())
                .messageType(event.getMessageType() != null ? event.getMessageType() : "TEXT")
                .fileUrl(event.getFileUrl())
                .timestamp(event.getTimestamp())
                .build();

        messageRepository.save(message);
        log.info("Сообщение сохранено в MongoDB: id={}", message.getId());
    }
}
