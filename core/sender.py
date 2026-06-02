
import pyperclip, pyautogui

def send_text(text):
    pyperclip.copy(text)
    pyautogui.hotkey("ctrl","v")
