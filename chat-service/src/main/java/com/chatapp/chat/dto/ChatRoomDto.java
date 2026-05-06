package com.chatapp.chat.dto;

import lombok.AllArgsConstructor;
import lombok.Builder;
import lombok.Data;

import java.time.LocalDateTime;
import java.util.Set;

@Data
@Builder
@AllArgsConstructor
public class ChatRoomDto {

    private Long id;
    private String name;
    private String type;
    private Long creatorId;
    private String avatarUrl;
    private LocalDateTime createdAt;
    private Set<Long> participantIds;
}
