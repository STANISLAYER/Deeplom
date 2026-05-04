package com.chatapp.notification.model;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class Notification {

    private String id;
    private Long chatRoomId;
    private Long senderId;
    private String senderUsername;
    private String content;
    private LocalDateTime timestamp;
    private boolean read;
}
