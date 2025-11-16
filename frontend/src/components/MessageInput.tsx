import React, { useState, useRef, KeyboardEvent, ChangeEvent } from "react";

type MessageInputProps = {
  onSend: (text: string) => void | Promise<void>;
  placeholder?: string;
  autoFocus?: boolean;
  onToggleVoice?: () => void;
  isRecording?: boolean;
  onAttach?: (file: File) => void;
  sendLabel?: string;
};

export default function MessageInput({
  onSend,
  placeholder = "Message JARRY...",
  autoFocus = true,
  onToggleVoice,
  isRecording = false,
  onAttach,
  sendLabel = "Send",
}: MessageInputProps) {
  const [text, setText] = useState("");
  const [sending, setSending] = useState(false);
  const fileInputRef = useRef<HTMLInputElement | null>(null);

  const handleSend = async () => {
    const trimmed = text.trim();
    if (!trimmed) return;
    try {
      setSending(true);
      // support both sync and async send handlers
      await Promise.resolve(onSend(trimmed));
      setText("");
    } catch (err) {
      // optionally surface error in UI — for now just log
      // later you can show toasts or error bubbles
      // console.error("Send failed", err);
    } finally {
      setSending(false);
    }
  };

  const handleKeyDown = (e: KeyboardEvent<HTMLTextAreaElement>) => {
    // Enter = send, Shift+Enter = newline
    if (e.key === "Enter" && !e.shiftKey) {
      e.preventDefault();
      if (!sending) handleSend();
    }
  };

  const onFileChange = (e: ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files && e.target.files[0];
    if (!file) return;
    if (onAttach) onAttach(file);
    // reset so same file can be attached again if needed
    e.currentTarget.value = "";
  };

  const openFilePicker = () => {
    fileInputRef.current?.click();
  };

  return (
    <div className="input-bar" role="region" aria-label="Message input area">
      <input
        ref={fileInputRef}
        type="file"
        accept="*/*"
        style={{ display: "none" }}
        onChange={onFileChange}
        aria-hidden
      />

      <button
        type="button"
        onClick={openFilePicker}
        className="send-btn"
        title="Attach file"
        aria-label="Attach file"
        style={{ marginRight: 8, padding: "8px 10px", borderRadius: 12 }}
      >
        {/* Paperclip SVG */}
        <svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden>
          <path
            d="M21 12.5V7a4 4 0 0 0-8 0v7a3 3 0 0 0 6 0V8.5"
            stroke="currentColor"
            strokeWidth="1.6"
            strokeLinecap="round"
            strokeLinejoin="round"
            opacity="0.9"
          />
          <path
            d="M7 12.5v6a4 4 0 0 0 8 0v-9"
            stroke="currentColor"
            strokeWidth="1.6"
            strokeLinecap="round"
            strokeLinejoin="round"
            opacity="0.6"
          />
        </svg>
      </button>

      <textarea
        className="input-field"
        placeholder={placeholder}
        value={text}
        autoFocus={autoFocus}
        onChange={(e) => setText(e.target.value)}
        onKeyDown={handleKeyDown}
        rows={1}
        aria-label="Message text"
        style={{
          resize: "none",
          padding: "8px 10px",
          maxHeight: 160,
          lineHeight: 1.4,
        }}
      />

      {/* Mic Toggle */}
      {onToggleVoice ? (
        <button
          type="button"
          onClick={onToggleVoice}
          className="send-btn"
          aria-pressed={isRecording}
          title={isRecording ? "Stop recording" : "Start voice mode"}
          style={{
            marginLeft: 8,
            marginRight: 8,
            padding: "8px 10px",
            borderRadius: 12,
            background: isRecording
              ? "linear-gradient(135deg,#ff6b6b,#ff3d71)"
              : undefined,
          }}
        >
          {isRecording ? (
            // Recording icon (dot)
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden>
              <circle cx="12" cy="8" r="3" fill="white" />
              <path d="M19 11a7 7 0 01-14 0" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" />
            </svg>
          ) : (
            // Mic icon
            <svg width="16" height="16" viewBox="0 0 24 24" fill="none" aria-hidden>
              <path d="M12 14a3 3 0 0 0 3-3V6a3 3 0 0 0-6 0v5a3 3 0 0 0 3 3z" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" strokeLinejoin="round"/>
              <path d="M19 11a7 7 0 01-14 0" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" strokeLinejoin="round"/>
              <path d="M12 19v3" stroke="currentColor" strokeWidth="1.4" strokeLinecap="round" strokeLinejoin="round"/>
            </svg>
          )}
        </button>
      ) : null}

      <button
        type="button"
        onClick={handleSend}
        disabled={sending || text.trim() === ""}
        className="send-btn"
        aria-label={sendLabel}
        title={sendLabel}
        style={{
          marginLeft: 4,
          padding: "10px 14px",
          borderRadius: 14,
          opacity: sending ? 0.7 : 1,
          pointerEvents: sending ? "none" : "auto",
        }}
      >
        {/* Send icon */}
        <svg width="18" height="18" viewBox="0 0 24 24" fill="none" aria-hidden>
          <path d="M22 2L11 13" stroke="white" strokeWidth="1.6" strokeLinecap="round" strokeLinejoin="round" />
          <path d="M22 2l-7 20  -2-7-9-2 18-11z" stroke="white" strokeWidth="1.2" strokeLinecap="round" strokeLinejoin="round" opacity="0.9" />
        </svg>
      </button>
    </div>
  );
}
