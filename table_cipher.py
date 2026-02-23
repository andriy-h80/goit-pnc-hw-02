
# =========================
# Табличний шифр 
# =========================

def get_column_order(key):
    """Повертає порядок колонок за сортуванням букв ключа"""
    return [i[0] for i in sorted(enumerate(key), key=lambda x: x[1])]

def table_encrypt(text, key):
    text = text.replace("\n", "")  # прибираємо переноси рядків
    n = len(key)
    # доповнюємо текст до кратного ключу
    padding = (n - len(text) % n) % n
    text += 'X' * padding  # X як заповнювач

    rows = [text[i:i+n] for i in range(0, len(text), n)]
    order = get_column_order(key)

    cipher_text = ''
    for idx in order:
        for row in rows:
            cipher_text += row[idx]

    return cipher_text

def table_decrypt(cipher_text, key):
    n = len(key)
    num_rows = len(cipher_text) // n
    order = get_column_order(key)

    # Створюємо матрицю
    matrix = [''] * n
    index = 0
    for idx in order:
        matrix[idx] = cipher_text[index:index+num_rows]
        index += num_rows

    # Читаємо по рядках
    plain_text = ''
    for i in range(num_rows):
        for j in range(n):
            plain_text += matrix[j][i]

    # Прибираємо заповнювачі
    return plain_text.rstrip('X')
