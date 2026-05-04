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

  subscriptions[destination] = stompClient.subscribe(destination, (message) => {
    const parsed = JSON.parse(message.body);
    onMessage(parsed);
  });
};

export const unsubscribeFromChat = (chatRoomId) => {
  const destination = `/topic/chat/${chatRoomId}`;
  if (subscriptions[destination]) {
    subscriptions[destination].unsubscribe();
    delete subscriptions[destination];
  }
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
};
