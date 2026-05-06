package com.chatapp.message.model;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;
import lombok.NoArgsConstructor;
import org.springframework.data.annotation.Id;
import org.springframework.data.mongodb.core.index.Indexed;
import org.springframework.data.mongodb.core.mapping.Document;

import java.time.LocalDateTime;

@Document(collection = "messages")
@Data
@Builder
@NoArgsConstructor
@AllArgsConstructor
public class Message {

    @Id
    private String id;

    @Indexed
    private Long chatRoomId;

    private Long senderId;

    private String senderUsername;

    private String content;

    @Builder.Default
    private String messageType = "TEXT"; // TEXT, IMAGE, VIDEO, VOICE

    private String fileUrl;

    @Indexed
    private LocalDateTime timestamp;

    @Builder.Default
    private MessageStatus status = MessageStatus.DELIVERED;
}
