package com.chatapp.chat.controller;

import com.chatapp.chat.dto.ChatRoomDto;
import com.chatapp.chat.dto.CreateChatRequest;
import com.chatapp.chat.service.ChatService;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import org.springframework.http.HttpStatus;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/chats")
@RequiredArgsConstructor
public class ChatController {

    private final ChatService chatService;

    @PostMapping
    public ResponseEntity<ChatRoomDto> createChat(
            @Valid @RequestBody CreateChatRequest request,
            @RequestHeader("X-User-Id") Long userId) {
        ChatRoomDto chat = chatService.createChat(request, userId);
        return ResponseEntity.status(HttpStatus.CREATED).body(chat);
    }

    @GetMapping
    public ResponseEntity<List<ChatRoomDto>> getUserChats(
            @RequestHeader("X-User-Id") Long userId) {
        return ResponseEntity.ok(chatService.getUserChats(userId));
    }

    @GetMapping("/{chatId}")
    public ResponseEntity<ChatRoomDto> getChatById(@PathVariable Long chatId) {
        return ResponseEntity.ok(chatService.getChatById(chatId));
    }

    @PostMapping("/{chatId}/participants/{participantId}")
    public ResponseEntity<ChatRoomDto> addParticipant(
            @PathVariable Long chatId,
            @PathVariable Long participantId) {
        return ResponseEntity.ok(chatService.addParticipant(chatId, participantId));
    }
}
