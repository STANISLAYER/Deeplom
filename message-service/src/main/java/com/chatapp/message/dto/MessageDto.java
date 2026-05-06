package com.chatapp.message.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;

import java.time.LocalDateTime;

@Data
@Builder
@AllArgsConstructor
public class MessageDto {

    private String id;
    private Long chatRoomId;
    private Long senderId;
    private String senderUsername;
    private String content;
    private String messageType;
    private String fileUrl;
    private LocalDateTime timestamp;
    private String status;
}
