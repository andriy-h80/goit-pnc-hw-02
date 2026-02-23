
# =========================
# Шифр Віженера 
# =========================

def extend_key(text, key):
    key_extended = []
    key_index = 0

    for char in text:
        if char.isalpha():
            key_extended.append(key[key_index % len(key)])
            key_index += 1
        else:
            key_extended.append(None)  # для пробілів та знаків

    return key_extended


def vigenere_encrypt(text, key):
    key = key.upper()
    key_extended = extend_key(text, key)
    cipher_text = []

    for i, char in enumerate(text):
        if char.isalpha():
            shift = ord(key_extended[i]) - ord('A')

            if char.isupper():
                x = (ord(char) - ord('A') + shift) % 26 + ord('A')
            else:
                x = (ord(char) - ord('a') + shift) % 26 + ord('a')

            cipher_text.append(chr(x))
        else:
            cipher_text.append(char)

    return ''.join(cipher_text)


def vigenere_decrypt(cipher_text, key):
    key = key.upper()
    key_extended = extend_key(cipher_text, key)
    original_text = []

    for i, char in enumerate(cipher_text):
        if char.isalpha():
            shift = ord(key_extended[i]) - ord('A')

            if char.isupper():
                x = (ord(char) - ord('A') - shift) % 26 + ord('A')
            else:
                x = (ord(char) - ord('a') - shift) % 26 + ord('a')

            original_text.append(chr(x))
        else:
            original_text.append(char)

    return ''.join(original_text)
