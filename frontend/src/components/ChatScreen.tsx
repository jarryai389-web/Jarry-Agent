import React, { useState, useEffect, useRef } from 'react';
import { MessageBubble } from './MessageBubble';
import { ChatInput } from './ChatInput';
import { TypingIndicator } from './TypingIndicator';
import { chatAPI, Message } from '../api';
import { theme } from '../theme';
import '../styles/chat.css';

export default function ChatScreen() {
  const [messages, setMessages] = useState<Message[]>([]);
  const [isTyping, setIsTyping] = useState(false);
  const [isConnected, setIsConnected] = useState(false);
  const messagesEndRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    // Initialize WebSocket connection
    chatAPI.onMessage((message) => {
      setMessages(prev => [...prev, message]);
      setIsTyping(false);
    });

    chatAPI.onConnectionStatusChange((connected) => {
      setIsConnected(connected);
    });

    // Add welcome message
    const welcomeMessage: Message = {
      id: 'welcome',
      sender: 'jarry',
      text: 'oyee bhai 😭🔥 — JARRY yahan hai! Kya madad chahiye?',
      timestamp: new Date(),
    };
    setMessages([welcomeMessage]);

    return () => {
      chatAPI.disconnect();
    };
  }, []);

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  const handleSendMessage = (text: string) => {
    const userMessage: Message = {
      id: Date.now().toString(),
      sender: 'user',
      text,
      timestamp: new Date(),
    };

    setMessages(prev => [...prev, userMessage]);
    setIsTyping(true);
    chatAPI.sendMessage(text);
  };

  return (
    <div className="chat-screen">
      {/* Connection Status Banner */}
      {!isConnected && (
        <div className="connection-banner">
          🔴 Disconnected - Reconnecting...
        </div>
      )}

      {/* Chat Container */}
      <div className="chat-container">
        <div className="messages-container">
          {messages.map((message) => (
            <MessageBubble
              key={message.id}
              message={message}
              isUser={message.sender === 'user'}
            />
          ))}
          {isTyping && <TypingIndicator />}
          <div ref={messagesEndRef} />
        </div>

        <ChatInput
          onSendMessage={handleSendMessage}
          disabled={!isConnected}
        />
      </div>
    </div>
  );
}
