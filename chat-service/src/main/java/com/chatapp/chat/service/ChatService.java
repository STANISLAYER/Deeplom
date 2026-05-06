package com.chatapp.chat.service;

import com.chatapp.chat.dto.ChatRoomDto;
import com.chatapp.chat.dto.CreateChatRequest;
import com.chatapp.chat.model.ChatParticipant;
import com.chatapp.chat.model.ChatRoom;
import com.chatapp.chat.model.ChatType;
import com.chatapp.chat.repository.ChatParticipantRepository;
import com.chatapp.chat.repository.ChatRoomRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import java.util.List;
import java.util.Set;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
public class ChatService {

    private final ChatRoomRepository chatRoomRepository;
    private final ChatParticipantRepository chatParticipantRepository;

    @Transactional
    public ChatRoomDto createChat(CreateChatRequest request, Long creatorId) {
        ChatRoom chatRoom = ChatRoom.builder()
                .name(request.getName())
                .type(ChatType.valueOf(request.getType().toUpperCase()))
                .creatorId(creatorId)
                .build();

        chatRoom = chatRoomRepository.save(chatRoom);

        // Добавляем создателя как участника
        ChatParticipant creatorParticipant = ChatParticipant.builder()
                .chatRoom(chatRoom)
                .userId(creatorId)
                .build();
        chatRoom.getParticipants().add(creatorParticipant);

        // Добавляем остальных участников
        for (Long participantId : request.getParticipantIds()) {
            if (!participantId.equals(creatorId)) {
                ChatParticipant participant = ChatParticipant.builder()
                        .chatRoom(chatRoom)
                        .userId(participantId)
                        .build();
                chatRoom.getParticipants().add(participant);
            }
        }

        chatRoom = chatRoomRepository.save(chatRoom);
        return toDto(chatRoom);
    }

    public List<ChatRoomDto> getUserChats(Long userId) {
        return chatRoomRepository.findAllByParticipantUserId(userId)
                .stream()
                .map(this::toDto)
                .collect(Collectors.toList());
    }

    public ChatRoomDto getChatById(Long chatId) {
        ChatRoom chatRoom = chatRoomRepository.findById(chatId)
                .orElseThrow(() -> new RuntimeException("Чат не найден"));
        return toDto(chatRoom);
    }

    @Transactional
    public ChatRoomDto addParticipant(Long chatId, Long userId) {
        ChatRoom chatRoom = chatRoomRepository.findById(chatId)
                .orElseThrow(() -> new RuntimeException("Чат не найден"));

        if (chatParticipantRepository.existsByChatRoomIdAndUserId(chatId, userId)) {
            throw new RuntimeException("Пользователь уже является участником чата");
        }

        ChatParticipant participant = ChatParticipant.builder()
                .chatRoom(chatRoom)
                .userId(userId)
                .build();
        chatRoom.getParticipants().add(participant);

        chatRoom = chatRoomRepository.save(chatRoom);
        return toDto(chatRoom);
    }

    @Transactional
    public ChatRoomDto updateAvatar(Long chatId, String avatarUrl) {
        ChatRoom chatRoom = chatRoomRepository.findById(chatId)
                .orElseThrow(() -> new RuntimeException("Чат не найден"));
        chatRoom.setAvatarUrl(avatarUrl);
        chatRoom = chatRoomRepository.save(chatRoom);
        return toDto(chatRoom);
    }

    @Transactional
    public void deleteChat(Long chatId, Long userId) {
        ChatRoom chatRoom = chatRoomRepository.findById(chatId)
                .orElseThrow(() -> new RuntimeException("Чат не найден"));
        if (!chatRoom.getCreatorId().equals(userId)) {
            throw new RuntimeException("Только создатель может удалить чат");
        }
        chatRoomRepository.delete(chatRoom);
    }

    public boolean isParticipant(Long chatId, Long userId) {
        return chatParticipantRepository.existsByChatRoomIdAndUserId(chatId, userId);
    }

    private ChatRoomDto toDto(ChatRoom chatRoom) {
        Set<Long> participantIds = chatRoom.getParticipants().stream()
                .map(ChatParticipant::getUserId)
                .collect(Collectors.toSet());

        return ChatRoomDto.builder()
                .id(chatRoom.getId())
                .name(chatRoom.getName())
                .type(chatRoom.getType().name())
                .creatorId(chatRoom.getCreatorId())
                .avatarUrl(chatRoom.getAvatarUrl())
                .createdAt(chatRoom.getCreatedAt())
                .participantIds(participantIds)
                .build();
    }
}
