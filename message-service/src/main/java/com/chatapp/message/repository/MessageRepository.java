package com.chatapp.message.repository;

import com.chatapp.message.model.Message;
import org.springframework.data.domain.Page;
import org.springframework.data.domain.Pageable;
import org.springframework.data.mongodb.repository.MongoRepository;
import org.springframework.stereotype.Repository;

import java.util.List;

@Repository
public interface MessageRepository extends MongoRepository<Message, String> {

    Page<Message> findByChatRoomIdOrderByTimestampDesc(Long chatRoomId, Pageable pageable);

    List<Message> findByChatRoomIdOrderByTimestampAsc(Long chatRoomId);

    List<Message> findByContentContainingIgnoreCaseAndChatRoomId(String keyword, Long chatRoomId);
}
