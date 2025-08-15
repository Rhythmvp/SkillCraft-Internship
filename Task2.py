from PIL import Image
import numpy as np
from tkinter import Tk
from tkinter.filedialog import askopenfilename
import cv2
from colorama import Fore, Style, init

init(autoreset=True)  # For colored terminal text
def encrypt_image(path, key):
    img = Image.open(path)
    arr = np.array(img, dtype=np.int16)  # Use larger int type to avoid overflow
    encrypted_arr = (arr + key) % 256
    encrypted_img = Image.fromarray(encrypted_arr.astype('uint8'))
    encrypted_img.save("encrypted.png")
    print(Fore.GREEN + "✅ Image encrypted and saved as encrypted.png")
    return "encrypted.png"

def decrypt_image(path, key):
    img = Image.open(path)
    arr = np.array(img, dtype=np.int16)  # Avoid overflow on subtraction
    decrypted_arr = (arr - key) % 256
    decrypted_img = Image.fromarray(decrypted_arr.astype('uint8'))
    decrypted_img.save("decrypted.png")
    print(Fore.CYAN + "✅ Image decrypted and saved as decrypted.png")
    return "decrypted.png"


# --- Main program ---
print(Fore.YELLOW + "Select the image file...")
Tk().withdraw()
file_path = askopenfilename(filetypes=[("Image files", "*.png;*.jpg;*.jpeg")])

if not file_path:
    print(Fore.RED + "❌ No file selected. Exiting...")
    exit()

choice = input(Fore.MAGENTA + "Encrypt or Decrypt? ").lower()
key = int(input(Fore.BLUE + "Enter numeric key: "))

print(Fore.YELLOW + "Processing, please wait...")

if choice == "encrypt":
    output_path = encrypt_image(file_path, key)
else:
    output_path = decrypt_image(file_path, key)

# Show original and processed images
original = cv2.imread(file_path)
processed = cv2.imread(output_path)

cv2.imshow("Original Image", original)
cv2.imshow("Processed Image", processed)
print(Fore.GREEN + "👀 Close the image windows to finish...")
cv2.waitKey(0)
cv2.destroyAllWindows()

