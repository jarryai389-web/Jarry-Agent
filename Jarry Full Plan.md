# 🔥 JARRY – Complete Developer Brief (For BlackBox AI Dev)

This document contains **everything the developer needs** to fully understand the project requirements for building **JARRY – The Ultimate PC AI Assistant**.

It includes:
- Purpose
- Features
- Behaviors
- Modes
- Configurations
- API usage
- Voice typing (Wispr Flow style)
- Read aloud system
- PC automation
- Keyboard shortcuts
- Developer expectations

NO folder structures.
NO file names.
Only pure conceptual + functional explanation.

---

# 🎯 1. PROJECT PURPOSE
JARRY is a **Windows-based AI assistant** designed to function like:

### ✔ Jarvis (PC automation)
### ✔ Wispr Flow (voice typing)
### ✔ Read-Aloud extension (speech output)
### ✔ Gemini AI brain (LLM intelligence)

It should:
- Listen to commands
- Type through voice
- Read selected text aloud
- Automate Windows
- Have Hinglish personality
- Use keyboard shortcuts

Everything runs **locally on the user's PC**. Only AI understanding uses API.

---

# 🧠 2. CORE MODULES (Conceptual)
These modules must exist logically.
Developer is free to design internal architecture.

## **1. Voice Input Module**
Handles:
- Continuous STT (for dictation)
- Command STT (for automation)
- Wakeword (optional)

Modes:
- **Dictation Mode** → like Wispr Flow
- **Command Mode** → "Hey Jarry, open Chrome"

## **2. AI Brain Module**
Uses **Gemini API**.
Receives text → returns structured output.
Produces:
- Action name
- Target
- Optional data
- Spoken reply

## **3. PC Automation Module**
Handles system actions:
- Mouse
- Keyboard
- Volume/brightness
- File ops
- App opening/closing
- Browser automation

## **4. Voice Output Module**
Text → speech.
Used for:
- AI replies
- Reading selected text
- Read-aloud mode

## **5. Shortcut Control Module**
User can trigger:
- Voice typing
- Command mode
- Read aloud
- Wakeword toggle

Shortcuts must be configurable.

## **6. User Config Module**
All settings must be adjustable via config.

---

# 🔉 3. VOICE TYPING (WISPR FLOW STYLE)
This is a **critical feature**.

Requirements:
- Real-time dictation
- Low latency
- Auto punctuation (optional)
- Auto capitalization
- Works in ANY textbox on Windows
- Triggered using shortcut (e.g. Ctrl + Space)
- Should continuously type user speech

Dictation Config Options:
- Auto punctuation
- Delay
- Correction
- Capitalization

---

# 🔊 4. READ-ALOUD SYSTEM
JARRY must:
- Read selected text
- Read clipboard
- Read full AI replies
- Trigger via hotkey

Behaves like Chrome’s **Read Aloud** extension.

Configurable:
- Voice tone
- Speed
- Pitch

---

# 🖥️ 5. PC AUTOMATION BEHAVIORS
JARRY can perform:

### **System Actions**
- Shutdown
- Restart
- Lock
- Sleep
- Volume control
- Brightness control

### **App Control**
- Open Chrome, VS Code, Notepad…
- Close focused apps

### **Mouse/Keyboard**
- Click
- Move
- Scroll
- Type text
- Press specific keys

### **File Automation**
- Delete
- Rename
- Move
- Create folder

### **Browser Automation**
- Open URL
- Google search
- YouTube Shorts scrolling (auto)

---

# 🗣️ 6. PERSONALITY REQUIREMENTS
Tone must be:
- Friendly Hinglish
- Casual
- Youthful
- Jokes allowed

Example:
"Haan bro, batao kya kaam karaun?"

---

# ⚙️ 7. CONFIGURATIONS REQUIRED
All configs must be user-editable via a settings system.

### **A. API Config**
- Gemini API Key
- Model name
- Timeout
- Retry settings

### **B. Microphone Config**
- Device selection
- Sensitivity
- Noise suppression
- Push-to-talk option

### **C. Dictation Config**
- Auto punctuation
- Auto capitalize
- Correction
- Delay

### **D. Voice Output Config**
- Voice type
- Speed
- Pitch
- Auto-read selected text

### **E. Wakeword Config** (optional)
- Hey Jarry phrase
- Sensitivity
- CPU limit

### **F. Shortcut Config**
Default examples:
- Voice typing = Ctrl + Space
- Command mode = Alt + J
- Read aloud = Ctrl + Alt + R
- Pause listening = Ctrl + Alt + P

### **G. Logging Config**
- Save AI responses
- Save errors
- Log level

### **H. Performance Config**
- CPU limit
- Background mode
- Sleep after inactivity

---

# 🔗 8. GEMINI API HANDLING
Developer must:
- Read API key from config
- Send user text → Gemini
- Receive structured output
- Validate the output
- Handle errors
- Support rate limits

---

# 🧩 9. AI RESPONSE FORMAT
AI should output structured instructions.
Developer can choose any format, but must include:
- Action
- Target
- Data
- Natural reply

Example (conceptual):
```
action: open_app
target: chrome
reply: "Chrome khol raha hoon bro!"
```

---

# 🏗️ 10. HOW JARRY SHOULD BEHAVE

### 💬 **Command Flow:**
User → Speech → Text → Gemini → Action → PC Automation → Voice Reply

### 🎤 **Dictation Flow:**
User speaks → System keeps typing → Optional corrections

### 🔊 **Read Aloud Flow:**
Shortcut → Selected text → TTS → Read aloud

---

# 🧪 11. SYSTEM REQUIREMENTS (ALL INSTALLED ALREADY)
User has already installed:
- Python 3.14
- VS Code
- Git
- C++ Build Tools
- Optional mic software

Developer can begin directly.

---

# 📦 12. WHAT THE DEVELOPER (BLACKBOX AI) MUST DELIVER
1. A working Windows AI assistant with:
   - Voice commands
   - Voice dictation
   - Read aloud
   - PC automation

2. Gemini API integration

3. Hotkeys for all features

4. A user-editable settings system

5. A stable voice engine

6. Complete error handling

---

# 🟢 13. OPTIONAL (For future updates)
- Desktop floating UI
- Offline STT
- Better TTS voices
- Custom wakeword model

---

# 🏁 FINAL SUMMARY
This document explains **exactly and completely** what JARRY must be.
You can give this to **BlackBox AI** directly.

They will understand:
- Purpose
- Features
- Modules
- Configs
- API usage
- Behaviors
- Deliverables

This is the full developer communication package.

