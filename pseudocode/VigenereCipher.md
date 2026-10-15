# What is Vigenère Cipher ??

`Vigenère cipher is a polyalphabetic substitution cipher that encrypts alphabetic text using a keyword and multiple substitution alphabets.`

## Encryption

1. Start.
2. Input the plaintext.
3. Input the encryption key.
4. Repeat the key to match the plaintext length.
5. For each character in the plaintext:
   - If it is an English letter, convert it to an alphabet index (A = 0, B = 1, ..., Z = 25).
   - Calculate the encrypted index: `(plaintext index + key index) % 26`.
   - Convert the new index back into a letter.
   - Preserve non-alphabetic characters unchanged.
6. Display the ciphertext.
7. Stop.

## Decryption

1. Start.
2. Input the ciphertext.
3. Input the encryption key.
4. Repeat the key to match the ciphertext length.
5. For each character in the ciphertext:
   - If it is an English letter, convert it to an alphabet index.
   - Calculate the decrypted index: `(ciphertext index - key index + 26) % 26`.
   - Convert the new index back into a letter.
   - Preserve non-alphabetic characters unchanged.
6. Display the plaintext.
7. Stop.

## Vigenère Table

![Vigenère Table](images/vigenere.png)

## Example

**Plaintext:** `HELLO`

**Key:** `KEY`

**Repeated Key:** `KEYKE`

**Encryption Formula:** `C[i] = (P[i] + K[i]) % 26`

**Ciphertext:** `RIJVS`

**Decryption Formula:** `P[i] = (C[i] - K[i] + 26) % 26`

**Decrypted Text:** `HELLO`
