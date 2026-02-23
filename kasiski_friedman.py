
import re

from collections import Counter
from vigenere import vigenere_decrypt

# =========================
# Визначення ключа та розшифрування шифру Віженера без ключа
# =========================

def find_repeated_sequences_spacings(text, seq_len=3):
    """Повертає список проміжків між повторюваними послідовностями довжини seq_len"""
    seq_positions = {}
    spacings = []

    for i in range(len(text) - seq_len + 1):
        seq = text[i:i+seq_len]
        if seq in seq_positions:
            for pos in seq_positions[seq]:
                spacings.append(i - pos)
            seq_positions[seq].append(i)
        else:
            seq_positions[seq] = [i]
    return spacings

def get_factors(number):
    """Повертає всі фактори числа"""
    factors = []
    for i in range(2, number+1):
        if number % i == 0:
            factors.append(i)
    return factors

def kasiski_examination(text):
    """Метод Касіскі для визначення можливої довжини ключа"""
    text = re.sub(r'[^A-Z]', '', text.upper())
    spacings = find_repeated_sequences_spacings(text)
    factor_counts = Counter()

    for space in spacings:
        factors = get_factors(space)
        # ігноруємо занадто великі фактори
        factors = [f for f in factors if 2 <= f <= 20]
        factor_counts.update(factors)

    if not factor_counts:
        return None

    # беремо 5 найчастіших кандидатів
    most_common_factors = factor_counts.most_common(5)

    # вибираємо найбільший серед них
    probable_length = max(f[0] for f in most_common_factors)

    return probable_length

def friedman_test(text):
    """Тест Фрідмана для оцінки довжини ключа"""
    text = re.sub(r'[^A-Z]', '', text.upper())
    N = len(text)
    freqs = Counter(text)
    IC = sum(f*(f-1) for f in freqs.values()) / (N*(N-1))  # індекс співпадінь

    # Для англійської мови IC ≈ 0.066, випадкова текстова IC ≈ 0.038
    k = round((0.027 * N) / ((N-1)*IC - 0.038*N + 0.065))
    return k

def frequency_analysis(text):
    """Повертає найбільш частотні букви в тексті"""
    text = re.sub(r'[^A-Z]', '', text.upper())
    freqs = Counter(text)
    most_common = freqs.most_common()
    return most_common

def break_vigenere(cipher_text):
    clean_text = ''.join(c for c in cipher_text.upper() if c.isalpha())

    # 1. Знаходимо довжину ключа
    key_length = kasiski_examination(clean_text)

    if not key_length or key_length < 2:
        key_length = friedman_test(clean_text)

    key = ''

    # Англійські частоти букв
    english_freq = {
        'A':0.08167,'B':0.01492,'C':0.02782,'D':0.04253,'E':0.12702,
        'F':0.02228,'G':0.02015,'H':0.06094,'I':0.06966,'J':0.00153,
        'K':0.00772,'L':0.04025,'M':0.02406,'N':0.06749,'O':0.07507,
        'P':0.01929,'Q':0.00095,'R':0.05987,'S':0.06327,'T':0.09056,
        'U':0.02758,'V':0.00978,'W':0.02360,'X':0.00150,'Y':0.01974,
        'Z':0.00074
    }

    # 2. Знаходимо кожну букву ключа
    for i in range(key_length):
        subtext = clean_text[i::key_length]
        best_shift = 0
        min_chi = float('inf')

        for shift in range(26):
            decrypted = ''

            for c in subtext:
                x = (ord(c) - ord('A') - shift) % 26 + ord('A')
                decrypted += chr(x)

            # рахуємо chi-square
            N = len(decrypted)
            freqs = Counter(decrypted)

            chi = 0
            for letter in english_freq:
                observed = freqs.get(letter, 0)
                expected = english_freq[letter] * N
                chi += ((observed - expected) ** 2) / expected

            if chi < min_chi:
                min_chi = chi
                best_shift = shift

        key += chr(best_shift + ord('A'))

    decrypted_text = vigenere_decrypt(cipher_text, key)

    return key, decrypted_text
