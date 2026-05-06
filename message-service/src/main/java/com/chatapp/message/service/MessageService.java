package com.chatapp.message.service;

import com.chatapp.message.dto.MessageDto;
import com.chatapp.message.model.Message;
import com.chatapp.message.repository.MessageRepository;
import lombok.RequiredArgsConstructor;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.PageRequest;
import org.springframework.data.domain.Pageable;
import org.springframework.stereotype.Service;

import java.util.List;
import java.util.stream.Collectors;

@Service
@RequiredArgsConstructor
public class MessageService {

    private final MessageRepository messageRepository;

    public Page<MessageDto> getChatHistory(Long chatRoomId, int page, int size) {
        Pageable pageable = PageRequest.of(page, size);
        return messageRepository.findByChatRoomIdOrderByTimestampDesc(chatRoomId, pageable)
                .map(this::toDto);
    }

    public List<MessageDto> searchMessages(Long chatRoomId, String keyword) {
        return messageRepository
                .findByContentContainingIgnoreCaseAndChatRoomId(keyword, chatRoomId)
                .stream()
                .map(this::toDto)
                .collect(Collectors.toList());
    }

    private MessageDto toDto(Message message) {
        return MessageDto.builder()
                .id(message.getId())
                .chatRoomId(message.getChatRoomId())
                .senderId(message.getSenderId())
                .senderUsername(message.getSenderUsername())
                .content(message.getContent())
                .messageType(message.getMessageType())
                .fileUrl(message.getFileUrl())
                .timestamp(message.getTimestamp())
                .status(message.getStatus().name())
                .build();
    }
}
