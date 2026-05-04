package com.chatapp.notification.service;

import com.chatapp.notification.model.Notification;
import lombok.extern.slf4j.Slf4j;
import org.springframework.stereotype.Service;

import java.util.ArrayList;
import java.util.List;
import java.util.Map;
import java.util.UUID;
import java.util.concurrent.ConcurrentHashMap;
import java.util.stream.Collectors;

@Service
@Slf4j
public class NotificationService {

    // In-memory хранилище уведомлений (для демонстрации)
    private final Map<String, Notification> notifications = new ConcurrentHashMap<>();

    public void createNotification(Notification notification) {
        notification.setId(UUID.randomUUID().toString());
        notification.setRead(false);
        notifications.put(notification.getId(), notification);
        log.info("Создано уведомление: chatRoomId={}, от пользователя {}",
                notification.getChatRoomId(), notification.getSenderUsername());
    }

    public List<Notification> getUnreadNotifications() {
        return notifications.values().stream()
                .filter(n -> !n.isRead())
                .collect(Collectors.toList());
    }

    public List<Notification> getAllNotifications() {
        return new ArrayList<>(notifications.values());
    }

    public void markAsRead(String notificationId) {
        Notification notification = notifications.get(notificationId);
        if (notification != null) {
            notification.setRead(true);
        }
    }
}
