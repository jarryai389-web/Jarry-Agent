import pyautogui
import keyboard
import subprocess
import os
import webbrowser
import time

def open_app(app_name):
    try:
        if os.name == 'nt':  # Windows
            subprocess.Popen([app_name])
        else:
            subprocess.Popen([app_name])
        print(f"Opened app: {app_name}")
    except Exception as e:
        print(f"Error opening app {app_name}: {e}")

def close_window():
    try:
        pyautogui.hotkey('alt', 'f4')
        print("Closed active window")
    except Exception as e:
        print(f"Error closing window: {e}")

def take_screenshot(path):
    try:
        screenshot = pyautogui.screenshot()
        screenshot.save(path)
        print(f"Screenshot saved to {path}")
    except Exception as e:
        print(f"Error taking screenshot: {e}")

def type_text(text):
    try:
        pyautogui.typewrite(text)
        print(f"Typed: {text}")
    except Exception as e:
        print(f"Error typing text: {e}")

def press_key(key):
    try:
        pyautogui.press(key)
        print(f"Pressed key: {key}")
    except Exception as e:
        print(f"Error pressing key {key}: {e}")

def hold_key(key):
    try:
        pyautogui.keyDown(key)
        print(f"Holding key: {key}")
    except Exception as e:
        print(f"Error holding key {key}: {e}")

def release_key(key):
    try:
        pyautogui.keyUp(key)
        print(f"Released key: {key}")
    except Exception as e:
        print(f"Error releasing key {key}: {e}")

def hotkey(keys_list):
    try:
        pyautogui.hotkey(*keys_list)
        print(f"Pressed hotkey: {keys_list}")
    except Exception as e:
        print(f"Error pressing hotkey {keys_list}: {e}")

def scroll(amount):
    try:
        pyautogui.scroll(amount)
        print(f"Scrolled: {amount}")
    except Exception as e:
        print(f"Error scrolling: {e}")

def move_mouse(x, y):
    try:
        pyautogui.moveTo(x, y)
        print(f"Moved mouse to ({x}, {y})")
    except Exception as e:
        print(f"Error moving mouse: {e}")

def click(button="left"):
    try:
        pyautogui.click(button=button)
        print(f"Clicked {button} button")
    except Exception as e:
        print(f"Error clicking {button}: {e}")

def double_click():
    try:
        pyautogui.doubleClick()
        print("Double clicked")
    except Exception as e:
        print(f"Error double clicking: {e}")

def right_click():
    try:
        pyautogui.rightClick()
        print("Right clicked")
    except Exception as e:
        print(f"Error right clicking: {e}")

def get_active_window_title():
    try:
        title = pyautogui.getActiveWindowTitle()
        print(f"Active window title: {title}")
        return title
    except Exception as e:
        print(f"Error getting active window title: {e}")
        return None

def open_website(url):
    try:
        webbrowser.open(url)
        print(f"Opened website: {url}")
    except Exception as e:
        print(f"Error opening website {url}: {e}")

def youtube_search(query):
    try:
        url = f"https://www.youtube.com/results?search_query={query.replace(' ', '+')}"
        webbrowser.open(url)
        print(f"Searched YouTube for: {query}")
    except Exception as e:
        print(f"Error searching YouTube: {e}")

def create_file(path, text=""):
    try:
        with open(path, 'w') as f:
            f.write(text)
        print(f"Created file: {path}")
    except Exception as e:
        print(f"Error creating file {path}: {e}")

def write_file(path, text):
    try:
        with open(path, 'a') as f:
            f.write(text)
        print(f"Wrote to file: {path}")
    except Exception as e:
        print(f"Error writing to file {path}: {e}")

def read_file(path):
    try:
        with open(path, 'r') as f:
            content = f.read()
        print(f"Read file: {path}")
        return content
    except Exception as e:
        print(f"Error reading file {path}: {e}")
        return None

def delete_file(path):
    try:
        os.remove(path)
        print(f"Deleted file: {path}")
    except Exception as e:
        print(f"Error deleting file {path}: {e}")
