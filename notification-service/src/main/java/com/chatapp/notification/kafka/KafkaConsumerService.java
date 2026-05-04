package com.chatapp.notification.kafka;

import com.chatapp.notification.model.Notification;
import com.chatapp.notification.service.NotificationService;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
@Slf4j
public class KafkaConsumerService {

    private final NotificationService notificationService;

    @KafkaListener(topics = "chat-messages", groupId = "notification-service-group")
    public void consumeMessage(MessageEvent event) {
        log.info("Notification Service: получено событие из Kafka — chatRoomId={}, от {}",
                event.getChatRoomId(), event.getSenderUsername());

        Notification notification = Notification.builder()
                .chatRoomId(event.getChatRoomId())
                .senderId(event.getSenderId())
                .senderUsername(event.getSenderUsername())
                .content(event.getContent())
                .timestamp(event.getTimestamp())
                .build();

        notificationService.createNotification(notification);
    }
}
