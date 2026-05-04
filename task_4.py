def caesar_encrypt(text, shift=3):
    result = ""
    for char in text:
        if 'а' <= char <= 'я':
            result += chr((ord(char) - ord('а') + shift) % 32 + ord('а'))
        elif 'А' <= char <= 'Я':
            result += chr((ord(char) - ord('А') + shift) % 32 + ord('А'))
        elif 'a' <= char <= 'z':
            result += chr((ord(char) - ord('a') + shift) % 26 + ord('a'))
        elif 'A' <= char <= 'Z':
            result += chr((ord(char) - ord('A') + shift) % 26 + ord('A'))
        else:
            result += char
    return result


def caesar_decrypt(text, shift=3):
    return caesar_encrypt(text, -shift)


with open('resource/secret.txt', 'r', encoding='utf-8') as f:
    text = f.read()

encrypted = caesar_encrypt(text)
with open('resource/encrypted.txt', 'w', encoding='utf-8') as f:
    f.write(encrypted)

decrypted = caesar_decrypt(encrypted)
with open('resource/decrypted.txt', 'w', encoding='utf-8') as f:
    f.write(decrypted)

print("resource/encrypted.txt  (зашифровано)")
print("resource/decrypted.txt  (расшифровано)")