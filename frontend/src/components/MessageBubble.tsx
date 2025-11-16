import React from 'react';
import { Message } from '../api';
import { theme } from '../theme';
import '../styles/chat.css';

interface MessageBubbleProps {
  message: Message;
  isUser: boolean;
}

export function MessageBubble({ message, isUser }: MessageBubbleProps) {
  const bubbleStyle = {
    background: isUser ? theme.colors.userBubble : theme.colors.jarryBubble,
    border: `1px solid ${isUser ? theme.colors.highlight : theme.colors.accent2}`,
    boxShadow: isUser ? theme.shadows.neonCyan : theme.shadows.neonPurple,
  };

  return (
    <div className={`message-bubble ${isUser ? 'user' : 'jarry'}`}>
      <div className="bubble-content" style={bubbleStyle}>
        <div className="message-text">
          {message.text}
        </div>
        <div className="message-time">
          {message.timestamp.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })}
        </div>
      </div>
    </div>
  );
}
