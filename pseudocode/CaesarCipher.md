# What is Caesar Cipher ??

`Caesar cipher is a simple substitution cipher that replaces each letter in a message with another letter located a fixed number of positions further down or up the alphabet.`

## Encryption

1. Start.
2. Input the plaintext.
3. Input the encryption key.
4. Reduce the key to the range 0 to 25 using modulo 26.
5. For each character in the plaintext:
   - If it is an English letter, convert it to an alphabet index (A = 0, B = 1, ..., Z = 25).
   - Calculate the encrypted index: `(index + key) % 26`.
   - Convert the new index back into a letter.
   - Preserve non-alphabetic characters unchanged.
6. Display the ciphertext.
7. Stop.

## Decryption

1. Start.
2. Input the ciphertext.
3. Input the encryption key.
4. Reduce the key to the range 0 to 25.
5. For each character in the ciphertext:
   - If it is an English letter, convert it to an alphabet index.
   - Calculate the decrypted index: `(index - key + 26) % 26`.
   - Convert the new index back into a letter.
   - Preserve non-alphabetic characters unchanged.
6. Display the plaintext.
7. Stop.
