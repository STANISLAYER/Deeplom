package com.chatapp.message.kafka;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;

import java.time.LocalDateTime;

@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class MessageEvent {

    private Long chatRoomId;
    private Long senderId;
    private String senderUsername;
    private String content;
    private String messageType; // TEXT, IMAGE, VIDEO, VOICE
    private String fileUrl;
    private LocalDateTime timestamp;
}
