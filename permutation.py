
import math

# =========================
# Проста перестановка
# =========================

def get_permutation_order(key):
    """Повертає порядок стовпців за сортуванням букв ключа"""
    return [i[0] for i in sorted(enumerate(key), key=lambda x: x[1])]


def simple_permutation_encrypt(text, key):
    text = text.replace("\n", "")
    n = len(key)
    padding = (n - len(text) % n) % n
    text += 'X' * padding

    rows = [text[i:i+n] for i in range(0, len(text), n)]
    order = get_permutation_order(key)

    cipher_text = ''
    for idx in order:
        for row in rows:
            cipher_text += row[idx]

    return cipher_text


def simple_permutation_decrypt(cipher_text, key):
    n = len(key)
    num_rows = len(cipher_text) // n
    order = get_permutation_order(key)

    matrix = [''] * n
    index = 0
    for idx in order:
        matrix[idx] = cipher_text[index:index+num_rows]
        index += num_rows

    plain_text = ''
    for i in range(num_rows):
        for j in range(n):
            plain_text += matrix[j][i]

    return plain_text.rstrip('X')


# =========================
# Подвійна перестановка
# =========================

def double_permutation_encrypt(text, key1, key2):
    text = text.replace("\n", "")
    n1 = len(key1)
    n2 = len(key2)

    # Padding для кратності n1 * n2
    lcm = n1 * n2 // math.gcd(n1, n2)
    padding = (lcm - len(text) % lcm) % lcm
    text += 'X' * padding

    # Створюємо матрицю рядків для key1
    rows = [text[i:i+n1] for i in range(0, len(text), n1)]
    order1 = get_permutation_order(key1)

    # Перша перестановка
    first_pass = ''
    for idx in order1:
        for row in rows:
            first_pass += row[idx]

    # Друга перестановка по key2
    n_rows = len(first_pass) // n2
    rows2 = [first_pass[i:i+n2] for i in range(0, len(first_pass), n2)]
    order2 = get_permutation_order(key2)

    cipher_text = ''
    for idx in order2:
        for row in rows2:
            cipher_text += row[idx]

    return cipher_text


def double_permutation_decrypt(cipher_text, key1, key2):
    n2 = len(key2)
    n_rows2 = len(cipher_text) // n2
    order2 = get_permutation_order(key2)

    # Відновлюємо матрицю другої перестановки
    matrix2 = [''] * n2
    index = 0
    for idx in order2:
        matrix2[idx] = cipher_text[index:index+n_rows2]
        index += n_rows2

    first_pass = ''
    for i in range(n_rows2):
        for j in range(n2):
            first_pass += matrix2[j][i]

    # Відновлюємо матрицю першої перестановки
    n1 = len(key1)
    n_rows1 = len(first_pass) // n1
    order1 = get_permutation_order(key1)

    matrix1 = [''] * n1
    index = 0
    for idx in order1:
        matrix1[idx] = first_pass[index:index+n_rows1]
        index += n_rows1

    plain_text = ''
    for i in range(n_rows1):
        for j in range(n1):
            plain_text += matrix1[j][i]

    return plain_text.rstrip('X')
