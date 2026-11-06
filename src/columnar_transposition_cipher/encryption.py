"""Columnar Transposition Cipher - encryption module.

Can be imported by main.py or executed directly:
    python encryption.py
"""

from __future__ import annotations


def _column_order(key: str) -> list[int]:
    """Return original column indexes in ascending key-character order.

    Python's stable sorting makes repeated key characters deterministic:
    ties are resolved from left to right.
    """
    if not key:
        raise ValueError("Key must not be empty.")
    return sorted(range(len(key)), key=lambda index: (key[index].casefold(), index))


def encrypt(plaintext: str, key: str) -> str:
    """Encrypt plaintext using a keyword-based columnar transposition.

    Characters (including spaces and punctuation) are preserved. The final
    row may be incomplete; no padding character is added.
    """
    if not key:
        raise ValueError("Key must not be empty.")
    if not plaintext:
        return ""

    columns = len(key)
    matrix = [
        plaintext[start:start + columns]
        for start in range(0, len(plaintext), columns)
    ]

    ciphertext_parts = []
    for column_index in _column_order(key):
        ciphertext_parts.append(
            "".join(row[column_index] for row in matrix if column_index < len(row))
        )

    return "".join(ciphertext_parts)


def main() -> None:
    print("COLUMNAR TRANSPOSITION - ENCRYPTION")
    plaintext = input("Enter plaintext: ")
    key = input("Enter keyword: ")

    try:
        ciphertext = encrypt(plaintext, key)
    except ValueError as error:
        print(f"Error: {error}")
        return

    print(f"\nCiphertext: {ciphertext}")


if __name__ == "__main__":
    main()
