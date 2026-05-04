package com.chatapp.chat.repository;

import com.chatapp.chat.model.ChatParticipant;
import org.springframework.data.jpa.repository.JpaRepository;
import org.springframework.stereotype.Repository;

@Repository
public interface ChatParticipantRepository extends JpaRepository<ChatParticipant, Long> {

    boolean existsByChatRoomIdAndUserId(Long chatRoomId, Long userId);
}
