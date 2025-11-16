def parse_command(text):
    text = text.lower().strip()
    
    # Open app
    if text.startswith("open "):
        app = text[5:].strip()
        if app == "youtube":
            return ("open_website", {"url": "https://youtube.com"})
        return ("open_app", {"app_name": app})
    
    # Scroll
    if "scroll down" in text:
        return ("scroll", {"amount": -500})
    if "scroll up" in text:
        return ("scroll", {"amount": 500})
    
    # Clicks
    if "click" in text:
        if "double" in text:
            return ("double_click", {})
        if "right" in text:
            return ("right_click", {})
        return ("click", {})
    
    # Type text
    if text.startswith("type "):
        txt = text[5:].strip()
        return ("type_text", {"text": txt})
    
    # YouTube search
    if "search youtube for" in text:
        query = text.split("search youtube for", 1)[1].strip()
        return ("youtube_search", {"query": query})
    
    # Close window
    if "close window" in text or "close" in text:
        return ("close_window", {})
    
    # Screenshot
    if "screenshot" in text or "take screenshot" in text:
        return ("take_screenshot", {"path": "screenshot.png"})
    
    # Press key
    if text.startswith("press "):
        key = text[6:].strip()
        return ("press_key", {"key": key})
    
    # Hotkey
    if "hotkey" in text:
        # Simple parsing, assume space separated
        keys = text.replace("hotkey", "").strip().split()
        return ("hotkey", {"keys_list": keys})
    
    # Move mouse
    if "move mouse to" in text:
        parts = text.split("move mouse to", 1)[1].strip().split()
        if len(parts) >= 2:
            try:
                x, y = int(parts[0]), int(parts[1])
                return ("move_mouse", {"x": x, "y": y})
            except:
                pass
    
    # File operations
    if "create file" in text:
        parts = text.split("create file", 1)[1].strip().split(" ", 1)
        path = parts[0]
        content = parts[1] if len(parts) > 1 else ""
        return ("create_file", {"path": path, "text": content})
    
    if "write to file" in text:
        parts = text.split("write to file", 1)[1].strip().split(" ", 1)
        if len(parts) >= 2:
            path, txt = parts[0], parts[1]
            return ("write_file", {"path": path, "text": txt})
    
    if "read file" in text:
        path = text.split("read file", 1)[1].strip()
        return ("read_file", {"path": path})
    
    if "delete file" in text:
        path = text.split("delete file", 1)[1].strip()
        return ("delete_file", {"path": path})
    
    # Active window
    if "get active window" in text or "window title" in text:
        return ("get_active_window_title", {})
    
    return ("unknown", {})
