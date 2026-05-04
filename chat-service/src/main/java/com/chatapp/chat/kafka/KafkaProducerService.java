package com.chatapp.chat.kafka;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.kafka.core.KafkaTemplate;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
@Slf4j
public class KafkaProducerService {

    private static final String TOPIC_MESSAGES = "chat-messages";

    private final KafkaTemplate<String, MessageEvent> kafkaTemplate;

    public void sendMessageEvent(MessageEvent event) {
        log.info("Отправка события в Kafka: chatRoomId={}, senderId={}",
                event.getChatRoomId(), event.getSenderId());

        kafkaTemplate.send(TOPIC_MESSAGES, event.getChatRoomId().toString(), event);
    }
}
