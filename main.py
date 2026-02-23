
import os

from vigenere import vigenere_encrypt, vigenere_decrypt
from kasiski_friedman import break_vigenere
from permutation import simple_permutation_encrypt, simple_permutation_decrypt, double_permutation_encrypt, double_permutation_decrypt
from table_cipher import table_encrypt, table_decrypt

# -----------------------------
# 1. Зчитування тексту з файлу
# -----------------------------
base_dir = os.path.dirname(__file__)
file_path = os.path.join(base_dir, "text.txt")

with open(file_path, "r", encoding="utf-8") as file:
    original_text = file.read().replace("\n", "")  # прибираємо переноси рядків

# -----------------------------
# Шифр Віженера
# -----------------------------
key_vigenere = "CRYPTOGRAPHY"
cipher_vigenere = vigenere_encrypt(original_text, key_vigenere)
decipher_vigenere = vigenere_decrypt(cipher_vigenere, key_vigenere)

print("=== Шифр Віженера ===")
print("Зашифрований текст (Шифр Віженера):")
print(cipher_vigenere)
print("\nРозшифрований текст (Шифр Віженера):")
print(decipher_vigenere)
print("\n" + "="*80 + "\n")

# -----------------------------
# Шифр Віженера без ключа
# -----------------------------
found_key, decipher_vigenere_unknown = break_vigenere(cipher_vigenere)

print("=== Шифр Віженера без ключа ===")
print(f"Знайдена довжина ключа: {len(found_key)}")
print(f"Знайдений ключ: {found_key}")
print("Розшифрований текст:")
print(decipher_vigenere_unknown)
print("\n" + "="*80 + "\n")

# -----------------------------
# Проста перестановка
# -----------------------------
key_perm = "SECRET"
cipher_simple_perm = simple_permutation_encrypt(original_text, key_perm)
decipher_simple_perm = simple_permutation_decrypt(cipher_simple_perm, key_perm)

print("=== Проста перестановка ===")
print("Зашифрований текст (Проста перестановка):")
print(cipher_simple_perm)
print("\nРозшифрований текст (Проста перестановка):")
print(decipher_simple_perm)
print("\n" + "="*80 + "\n")

# -----------------------------
# Подвійна перестановка
# -----------------------------
key_perm1 = "SECRET"
key_perm2 = "CRYPTO"
cipher_double_perm = double_permutation_encrypt(original_text, key_perm1, key_perm2)
decipher_double_perm = double_permutation_decrypt(cipher_double_perm, key_perm1, key_perm2)

print("=== Подвійна перестановка ===")
print("Зашифрований текст (Подвійна перестановка):")
print(cipher_double_perm)
print("\nРозшифрований текст (Подвійна перестановка):")
print(decipher_double_perm)
print("\n" + "="*80 + "\n")

# -----------------------------
# Табличний шифр
# -----------------------------
key_table = "MATRIX"
cipher_table = table_encrypt(original_text, key_table)
decipher_table = table_decrypt(cipher_table, key_table)

print("=== Табличний шифр ===")
print("Зашифрований текст (Табличний шифр):")
print(cipher_table)
print("\nРозшифрований текст (Табличний шифр):")
print(decipher_table)
print("\n" + "="*80 + "\n")

# -----------------------------
# Шифр Віженера + Табличний шифр
# -----------------------------
key_table2 = "CRYPTO"
cipher_vig_table = table_encrypt(vigenere_encrypt(original_text, key_vigenere), key_table2)
decipher_vig_table = vigenere_decrypt(table_decrypt(cipher_vig_table, key_table2), key_vigenere)

print("=== Шифр Віженера + Табличний шифр ===")
print("Зашифрований текст (Шифр Віженера + Табличний шифр):")
print(cipher_vig_table)
print("\nРозшифрований текст (Шифр Віженера + Табличний шифр):")
print(decipher_vig_table)
