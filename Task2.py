from PIL import Image
import numpy as np

def encrypt_image(path, key):
    img = Image.open(path)
    arr = np.array(img)
    encrypted_arr = (arr + key) % 256
    encrypted_img = Image.fromarray(encrypted_arr.astype('uint8'))
    encrypted_img.save("encrypted.png")
    print("Image encrypted and saved as encrypted.png")

def decrypt_image(path, key):
    img = Image.open(path)
    arr = np.array(img)
    decrypted_arr = (arr - key) % 256
    decrypted_img = Image.fromarray(decrypted_arr.astype('uint8'))
    decrypted_img.save("decrypted.png")
    print("Image decrypted and saved as decrypted.png")

choice = input("Encrypt or Decrypt? ").lower()
path = input("Enter image path: ")
key = int(input("Enter numeric key: "))

if choice == "encrypt":
    encrypt_image(path, key)
else:
    decrypt_image(path, key)
