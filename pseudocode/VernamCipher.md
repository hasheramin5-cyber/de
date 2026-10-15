# What is Vernam Cipher ??

`Vernam cipher is a symmetric encryption technique that combines plaintext with a key of equal length to produce ciphertext. In a character-based implementation, letters are assigned numerical values (A = 0, B = 1, ..., Z = 25).`

## Encryption

1. Start.
2. Input the plaintext.
3. Input the encryption key with the same length as the plaintext.
4. For each character:
   - Convert the plaintext and key characters into numerical values (A = 0, B = 1, ..., Z = 25).
   - Apply the encryption formula: `C[i] = (P[i] + K[i]) % 26`.
5. Convert the resulting values back into letters.
6. Display the ciphertext.
7. Stop.

## Decryption

1. Start.
2. Input the ciphertext.
3. Input the original encryption key.
4. For each character:
   - Convert the ciphertext and key characters into numerical values.
   - Apply the decryption formula: `P[i] = (C[i] - K[i] + 26) % 26`.
5. Convert the resulting values back into letters.
6. Display the plaintext.
7. Stop.

## Example

**Plaintext:** `HELLO`

**Key:** `XMCKL`

**Encryption Formula:** `C[i] = (P[i] + K[i]) % 26`

**Ciphertext:** `EQNVZ`

**Decryption Formula:** `P[i] = (C[i] - K[i] + 26) % 26`

**Decrypted Text:** `HELLO`

---

## Advantages

- **Perfect Secrecy:** Provides perfect secrecy when implemented as a one-time pad with a truly random key used only once.
- **Strong Security:** A properly implemented one-time pad is theoretically unbreakable.
- **No Patterns:** Ciphertext does not reveal plaintext patterns when the one-time pad requirements are met.
- **Simple Algorithm:** Encryption and decryption use straightforward mathematical or XOR operations, depending on the implementation.

## Disadvantages

- **Key Management:** Requires secure generation and distribution of the key.
- **Key Reuse:** Reusing a key compromises security.
- **Key Storage:** Keys must be stored and protected securely.
- **Practicality:** Generating and distributing long random keys can be difficult.
- **Key Length:** The key must be at least as long as the message for a one-time pad.
