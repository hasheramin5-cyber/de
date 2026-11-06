"""Columnar Transposition Cipher - decryption module.

Can be imported by main.py or executed directly:
    python decryption.py
"""

from __future__ import annotations


def _column_order(key: str) -> list[int]:
    """Return original column indexes in ascending key-character order.

    Repeated characters are handled deterministically, left to right.
    """
    if not key:
        raise ValueError("Key must not be empty.")
    return sorted(range(len(key)), key=lambda index: (key[index].casefold(), index))


def decrypt(ciphertext: str, key: str) -> str:
    """Decrypt a columnar-transposition ciphertext.

    The encryption implementation does not pad the matrix. Therefore, the
    original column lengths can be reconstructed from ciphertext length
    and key length.
    """
    if not key:
        raise ValueError("Key must not be empty.")
    if not ciphertext:
        return ""

    columns = len(key)
    total_chars = len(ciphertext)
    full_rows, extra_chars = divmod(total_chars, columns)

    # With row-wise filling, the first `extra_chars` original columns
    # contain one additional character in the final row.
    original_column_lengths = [
        full_rows + (1 if column_index < extra_chars else 0)
        for column_index in range(columns)
    ]

    matrix_columns = [""] * columns
    cursor = 0

    # Ciphertext stores columns in keyword-sorted order. Restore each
    # chunk to its original column index.
    for column_index in _column_order(key):
        length = original_column_lengths[column_index]
        matrix_columns[column_index] = ciphertext[cursor:cursor + length]
        cursor += length

    # Read the reconstructed matrix row by row.
    plaintext_chars = []
    max_rows = max(original_column_lengths, default=0)

    for row_index in range(max_rows):
        for column_index in range(columns):
            column = matrix_columns[column_index]
            if row_index < len(column):
                plaintext_chars.append(column[row_index])

    return "".join(plaintext_chars)


def main() -> None:
    print("COLUMNAR TRANSPOSITION - DECRYPTION")
    ciphertext = input("Enter ciphertext: ")
    key = input("Enter keyword: ")

    try:
        plaintext = decrypt(ciphertext, key)
    except ValueError as error:
        print(f"Error: {error}")
        return

    print(f"\nDecrypted text: {plaintext}")


if __name__ == "__main__":
    main()
