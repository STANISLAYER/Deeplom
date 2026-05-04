package com.chatapp.message.controller;

import com.chatapp.message.dto.MessageDto;
import com.chatapp.message.service.MessageService;
import lombok.RequiredArgsConstructor;
import org.springframework.data.domain.Page;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.*;

import java.util.List;

@RestController
@RequestMapping("/api/messages")
@RequiredArgsConstructor
public class MessageController {

    private final MessageService messageService;

    @GetMapping("/chat/{chatRoomId}")
    public ResponseEntity<Page<MessageDto>> getChatHistory(
            @PathVariable Long chatRoomId,
            @RequestParam(defaultValue = "0") int page,
            @RequestParam(defaultValue = "50") int size) {
        return ResponseEntity.ok(messageService.getChatHistory(chatRoomId, page, size));
    }

    @GetMapping("/chat/{chatRoomId}/search")
    public ResponseEntity<List<MessageDto>> searchMessages(
            @PathVariable Long chatRoomId,
            @RequestParam String keyword) {
        return ResponseEntity.ok(messageService.searchMessages(chatRoomId, keyword));
    }
}
