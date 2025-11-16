import React from 'react';
import { theme } from '../theme';
import '../styles/chat.css';

export function TypingIndicator() {
  return (
    <div className="typing-indicator">
      <div className="typing-bubble">
        <div className="typing-dots">
          <span></span>
          <span></span>
          <span></span>
        </div>
        <div className="typing-text">JARRY is typing...</div>
      </div>
    </div>
  );
}
