# -*- coding: utf-8 -*-
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

path = 'C:/Users/samma/OneDrive/Рабочий стол/Deeplom/diploma_thesis.docx'
doc = Document(path)

def set_run(run, size=12, bold=False, italic=False, name='Times New Roman'):
    run.font.size = Pt(size)
    run.font.name = name
    run.bold = bold
    run.italic = italic
    rPr = run._element.get_or_add_rPr()
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), name)
    rFonts.set(qn('w:hAnsi'), name)
    rFonts.set(qn('w:cs'), name)
    rPr.insert(0, rFonts)

def add_chapter_title(text):
    doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(14)
    run = p.add_run(text.upper())
    set_run(run, size=14, bold=True)

def add_appendix_title(text):
    doc.add_page_break()
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.first_line_indent = Cm(0)
    p.paragraph_format.space_before = Pt(0)
    p.paragraph_format.space_after = Pt(12)
    run = p.add_run(text)
    set_run(run, size=14, bold=True)

def add_text(text, indent=1.25, space_after=6):
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    p.paragraph_format.first_line_indent = Cm(indent)
    p.paragraph_format.space_after = Pt(space_after)
    run = p.add_run(text)
    set_run(run, size=12)
    return p

def add_code_block(code, title=''):
    """Add a code listing with monospace font"""
    if title:
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(8)
        p.paragraph_format.space_after = Pt(6)
        run = p.add_run(title)
        set_run(run, size=10, bold=True, italic=True)

    for line in code.split('\n'):
        p = doc.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.LEFT
        p.paragraph_format.first_line_indent = Cm(0)
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        run = p.add_run(line if line else ' ')
        set_run(run, size=9, name='Consolas')


# ============================================================
# ПРИЛОЖЕНИЯ
# ============================================================
add_chapter_title('Приложения')

add_text(
    'В данном разделе представлены фрагменты исходного кода '
    'ключевых компонентов разработанной системы.'
)

# === Приложение А ===
add_appendix_title('Приложение А. Конфигурация Docker Compose')

add_code_block("""\
version: '3.8'

services:
  # PostgreSQL — для Auth Service и Chat Service
  postgres:
    image: postgres:16-alpine
    container_name: chat-postgres
    environment:
      POSTGRES_USER: chatapp
      POSTGRES_PASSWORD: chatapp123
    ports:
      - "5433:5432"
    volumes:
      - postgres-data:/var/lib/postgresql/data
      - ./init-db.sql:/docker-entrypoint-initdb.d/init-db.sql
    networks:
      - chat-network

  # MongoDB — для Message Service
  mongodb:
    image: mongo:7
    container_name: chat-mongodb
    environment:
      MONGO_INITDB_ROOT_USERNAME: chatapp
      MONGO_INITDB_ROOT_PASSWORD: chatapp123
      MONGO_INITDB_DATABASE: messages_db
    ports:
      - "27017:27017"
    volumes:
      - mongo-data:/data/db
    networks:
      - chat-network

  # Zookeeper — для Kafka
  zookeeper:
    image: confluentinc/cp-zookeeper:7.6.0
    container_name: chat-zookeeper
    environment:
      ZOOKEEPER_CLIENT_PORT: 2181
      ZOOKEEPER_TICK_TIME: 2000
    ports:
      - "2181:2181"
    networks:
      - chat-network

  # Apache Kafka — асинхронная коммуникация
  kafka:
    image: confluentinc/cp-kafka:7.6.0
    container_name: chat-kafka
    depends_on:
      - zookeeper
    ports:
      - "9092:9092"
    environment:
      KAFKA_BROKER_ID: 1
      KAFKA_ZOOKEEPER_CONNECT: zookeeper:2181
      KAFKA_ADVERTISED_LISTENERS: PLAINTEXT://localhost:9092
      KAFKA_OFFSETS_TOPIC_REPLICATION_FACTOR: 1
      KAFKA_AUTO_CREATE_TOPICS_ENABLE: "true"
    networks:
      - chat-network

volumes:
  postgres-data:
  mongo-data:

networks:
  chat-network:
    driver: bridge""", title='Листинг А.1 — docker-compose.yml')

# === Приложение Б ===
add_appendix_title('Приложение Б. Конфигурация API Gateway')

add_code_block("""\
server:
  port: 8080

spring:
  application:
    name: api-gateway
  cloud:
    gateway:
      discovery:
        locator:
          enabled: true
          lower-case-service-id: true
      routes:
        - id: auth-service
          uri: lb://auth-service
          predicates:
            - Path=/api/auth/**

        - id: chat-service
          uri: lb://chat-service
          predicates:
            - Path=/api/chats/**, /ws/**

        - id: message-service
          uri: lb://message-service
          predicates:
            - Path=/api/messages/**

        - id: notification-service
          uri: lb://notification-service
          predicates:
            - Path=/api/notifications/**

eureka:
  client:
    service-url:
      defaultZone: http://localhost:8761/eureka/

jwt:
  secret: mySecretKeyForJwtTokenGenerationAndValidation2024ChatApp""",
    title='Листинг Б.1 — application.yml (API Gateway)')

add_code_block("""\
package com.chatapp.gateway.filter;

import io.jsonwebtoken.Claims;
import io.jsonwebtoken.Jwts;
import io.jsonwebtoken.security.Keys;
import org.springframework.beans.factory.annotation.Value;
import org.springframework.cloud.gateway.filter.GatewayFilterChain;
import org.springframework.cloud.gateway.filter.GlobalFilter;
import org.springframework.core.Ordered;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpStatus;
import org.springframework.http.server.reactive.ServerHttpRequest;
import org.springframework.stereotype.Component;
import org.springframework.web.server.ServerWebExchange;
import reactor.core.publisher.Mono;

import javax.crypto.SecretKey;
import java.nio.charset.StandardCharsets;
import java.util.List;

@Component
public class JwtAuthenticationFilter implements GlobalFilter, Ordered {

    @Value("${jwt.secret}")
    private String jwtSecret;

    private final List<String> openEndpoints = List.of(
            "/api/auth/register",
            "/api/auth/login"
    );

    @Override
    public Mono<Void> filter(ServerWebExchange exchange,
                             GatewayFilterChain chain) {
        ServerHttpRequest request = exchange.getRequest();
        String path = request.getURI().getPath();

        if (isOpenEndpoint(path)) {
            return chain.filter(exchange);
        }

        String authHeader = request.getHeaders()
                .getFirst(HttpHeaders.AUTHORIZATION);
        if (authHeader == null || !authHeader.startsWith("Bearer ")) {
            exchange.getResponse().setStatusCode(HttpStatus.UNAUTHORIZED);
            return exchange.getResponse().setComplete();
        }

        String token = authHeader.substring(7);
        try {
            SecretKey key = Keys.hmacShaKeyFor(
                    jwtSecret.getBytes(StandardCharsets.UTF_8));
            Claims claims = Jwts.parser()
                    .verifyWith(key)
                    .build()
                    .parseSignedClaims(token)
                    .getPayload();

            ServerHttpRequest modifiedRequest = request.mutate()
                    .header("X-User-Id", claims.getSubject())
                    .header("X-User-Role",
                            claims.get("role", String.class))
                    .build();

            return chain.filter(
                    exchange.mutate().request(modifiedRequest).build());
        } catch (Exception e) {
            exchange.getResponse().setStatusCode(HttpStatus.UNAUTHORIZED);
            return exchange.getResponse().setComplete();
        }
    }

    private boolean isOpenEndpoint(String path) {
        return openEndpoints.stream().anyMatch(path::startsWith);
    }

    @Override
    public int getOrder() { return -1; }
}""", title='Листинг Б.2 — JwtAuthenticationFilter.java')

# === Приложение В ===
add_appendix_title('Приложение В. WebSocket: конфигурация и контроллер')

add_code_block("""\
package com.chatapp.chat.config;

import org.springframework.context.annotation.Configuration;
import org.springframework.messaging.simp.config.MessageBrokerRegistry;
import org.springframework.web.socket.config.annotation.*;

@Configuration
@EnableWebSocketMessageBroker
public class WebSocketConfig
        implements WebSocketMessageBrokerConfigurer {

    @Override
    public void configureMessageBroker(MessageBrokerRegistry config) {
        config.enableSimpleBroker("/topic");
        config.setApplicationDestinationPrefixes("/app");
    }

    @Override
    public void registerStompEndpoints(
            StompEndpointRegistry registry) {
        registry.addEndpoint("/ws")
                .setAllowedOriginPatterns("*")
                .withSockJS();
    }
}""", title='Листинг В.1 — WebSocketConfig.java')

add_code_block("""\
package com.chatapp.chat.controller;

import com.chatapp.chat.dto.ChatMessageDto;
import com.chatapp.chat.kafka.KafkaProducerService;
import com.chatapp.chat.kafka.MessageEvent;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.messaging.handler.annotation.*;
import org.springframework.messaging.simp.SimpMessagingTemplate;
import org.springframework.stereotype.Controller;
import java.time.LocalDateTime;

@Controller
@RequiredArgsConstructor
@Slf4j
public class WebSocketChatController {

    private final SimpMessagingTemplate messagingTemplate;
    private final KafkaProducerService kafkaProducerService;

    @MessageMapping("/chat/{chatRoomId}")
    public void sendMessage(
            @DestinationVariable Long chatRoomId,
            @Payload ChatMessageDto message) {

        message.setChatRoomId(chatRoomId);
        message.setTimestamp(LocalDateTime.now());

        // Синхронная доставка через WebSocket
        messagingTemplate.convertAndSend(
                "/topic/chat/" + chatRoomId, message);

        // Асинхронная обработка через Kafka
        MessageEvent event = MessageEvent.builder()
                .chatRoomId(chatRoomId)
                .senderId(message.getSenderId())
                .senderUsername(message.getSenderUsername())
                .content(message.getContent())
                .messageType(message.getMessageType() != null
                        ? message.getMessageType() : "TEXT")
                .fileUrl(message.getFileUrl())
                .timestamp(message.getTimestamp())
                .build();

        kafkaProducerService.sendMessageEvent(event);
    }
}""", title='Листинг В.2 — WebSocketChatController.java')

# === Приложение Г ===
add_appendix_title('Приложение Г. Kafka Consumer (Message Service)')

add_code_block("""\
package com.chatapp.message.kafka;

import com.chatapp.message.model.Message;
import com.chatapp.message.repository.MessageRepository;
import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import org.springframework.kafka.annotation.KafkaListener;
import org.springframework.stereotype.Service;

@Service
@RequiredArgsConstructor
@Slf4j
public class KafkaConsumerService {

    private final MessageRepository messageRepository;

    @KafkaListener(topics = "chat-messages",
                   groupId = "message-service-v3")
    public void consumeMessage(MessageEvent event) {
        log.info("Получено сообщение из Kafka: "
                + "chatRoomId={}, senderId={}",
                event.getChatRoomId(), event.getSenderId());

        Message message = Message.builder()
                .chatRoomId(event.getChatRoomId())
                .senderId(event.getSenderId())
                .senderUsername(event.getSenderUsername())
                .content(event.getContent())
                .messageType(event.getMessageType() != null
                        ? event.getMessageType() : "TEXT")
                .fileUrl(event.getFileUrl())
                .timestamp(event.getTimestamp())
                .build();

        messageRepository.save(message);
        log.info("Сообщение сохранено в MongoDB: id={}",
                message.getId());
    }
}""", title='Листинг Г.1 — KafkaConsumerService.java (Message Service)')

# === Приложение Д ===
add_appendix_title('Приложение Д. WebSocket-клиент (React)')

add_code_block("""\
import { Client } from '@stomp/stompjs';
import SockJS from 'sockjs-client';

const WEBSOCKET_URL = 'http://localhost:8082/ws';

let stompClient = null;
let subscriptions = {};

export const connect = (onConnected, onError) => {
  stompClient = new Client({
    webSocketFactory: () => new SockJS(WEBSOCKET_URL),
    reconnectDelay: 5000,
    heartbeatIncoming: 4000,
    heartbeatOutgoing: 4000,
    onConnect: () => {
      console.log('WebSocket connected');
      if (onConnected) onConnected();
    },
    onStompError: (frame) => {
      console.error('STOMP error:', frame);
      if (onError) onError(frame);
    },
    onDisconnect: () => {
      console.log('WebSocket disconnected');
    }
  });
  stompClient.activate();
};

export const disconnect = () => {
  if (stompClient) {
    Object.keys(subscriptions).forEach(key => {
      subscriptions[key].unsubscribe();
    });
    subscriptions = {};
    stompClient.deactivate();
    stompClient = null;
  }
};

export const subscribeToChat = (chatRoomId, onMessage) => {
  if (!stompClient || !stompClient.connected) {
    console.error('WebSocket not connected');
    return;
  }
  const destination = `/topic/chat/${chatRoomId}`;
  if (subscriptions[destination]) {
    subscriptions[destination].unsubscribe();
  }
  subscriptions[destination] = stompClient.subscribe(
    destination, (message) => {
      const parsed = JSON.parse(message.body);
      onMessage(parsed);
    }
  );
};

export const sendMessage = (chatRoomId, message) => {
  if (!stompClient || !stompClient.connected) {
    console.error('WebSocket not connected');
    return;
  }
  stompClient.publish({
    destination: `/app/chat/${chatRoomId}`,
    body: JSON.stringify(message)
  });
};

export const isConnected = () => {
  return stompClient && stompClient.connected;
};""", title='Листинг Д.1 — websocket.js (STOMP-клиент)')

doc.save(path)
print('Appendices added successfully!')
