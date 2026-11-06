# Columnar Transposition Cipher

A Python implementation of the **Columnar Transposition Cipher**, also known as the **Row-and-Column Transposition Cipher**. It demonstrates how a plaintext message can be rearranged using a keyword to produce ciphertext, and how the original message can be reconstructed with the same key.

> This is a classical educational cipher. It is not suitable for protecting real-world secrets or sensitive data.

## Table of Contents

- [Overview](#overview)
- [How It Works](#how-it-works)
- [Worked Example](#worked-example)
- [Encryption](#encryption)
- [Decryption](#decryption)
- [Project Structure](#project-structure)
- [Requirements](#requirements)
- [Run the Project](#run-the-project)
- [Use the Modules in Your Own Code](#use-the-modules-in-your-own-code)
- [Implementation Notes](#implementation-notes)
- [Limitations and Security](#limitations-and-security)
- [Suggested Visual](#suggested-visual)
- [Reference](#reference)
- [License](#license)

## Overview

The Columnar Transposition Cipher is a **transposition cipher**. Unlike a substitution cipher, it does not replace a plaintext character with another character. Instead, it changes the positions of the original characters.

The sender and receiver share a keyword. The keyword determines:

1. The number of columns in the writing grid.
2. The order in which those columns are read during encryption.
3. The order in which the columns are restored during decryption.

The plaintext is written into the grid from left to right, row by row. The columns are then read from top to bottom in the alphabetical order of the keyword characters.

## How It Works

### 1. Choose a keyword

For this example, use:

```text
Key: HACK
```

The keyword has four characters, so the grid has four columns.

### 2. Determine the column order

Sort the keyword characters alphabetically while keeping track of their original positions.

| Original position | 1 | 2 | 3 | 4 |
|---|---:|---:|---:|---:|
| Keyword character | H | A | C | K |
| Alphabetical rank | 3 | 1 | 2 | 4 |

The alphabetical reading order is therefore:

```text
A -> C -> H -> K
2 -> 3 -> 1 -> 4
```

In other words, read original column 2 first, then column 3, column 1, and finally column 4.

### 3. Write plaintext row by row

Example plaintext:

```text
WE ARE DISCOVERED
```

The spaces are part of the message and are preserved by this implementation. With a four-column key, the grid is:

```text
W | E |   | A
R | E |   | D
I | S | C | O
V | E | R | E
D
```

The final row is allowed to be incomplete. No filler character is needed.

### 4. Read columns in key order

For `HACK`, the original columns are read in this order:

1. Column 2 (A)
2. Column 3 (C)
3. Column 1 (H)
4. Column 4 (K)

The characters from each selected column are concatenated to create the ciphertext.

## Worked Example

A compact example using the same keyword:

```text
Plaintext:  HELLO WORLD
Keyword:    HACK
```

Write the plaintext into four columns:

```text
H | E | L | L
O |   | W | O
R | L | D
```

Read columns in the order `2, 3, 1, 4`:

```text
Column 2: E, space, L  -> "E L"
Column 3: L, W, D      -> "LWD"
Column 1: H, O, R      -> "HOR"
Column 4: L, O         -> "LO"
```

Ciphertext:

```text
E LLWDHORLO
```

The exact output retains every original character, including spaces.

## Encryption

Encryption converts plaintext into ciphertext.

1. Validate that the keyword is not empty.
2. Use the keyword length as the number of columns.
3. Split plaintext into rows of that width.
4. Sort the original column indexes by their keyword characters.
5. Read each selected column from top to bottom.
6. Join the column contents to produce ciphertext.

### Encryption flow

```text
Plaintext + Keyword
        |
        v
Create row-wise grid
        |
        v
Sort columns by keyword
        |
        v
Read columns top to bottom
        |
        v
Ciphertext
```

The `encrypt()` function is implemented in `encryption.py`.

## Decryption

Decryption reconstructs the original plaintext from ciphertext and the same keyword.

1. Validate that the keyword is not empty.
2. Calculate the number of full rows and the number of characters in the final partial row.
3. Determine the original length of every column.
4. Split ciphertext into column chunks in keyword-sorted order.
5. Place each chunk back into its original column.
6. Read the reconstructed grid row by row.

### Why calculate individual column lengths?

When the plaintext length is not divisible by the key length, the final row is incomplete. The first columns contain one more character than the remaining columns.

For example, if there are 11 characters and 4 columns:

```text
11 = (2 full rows x 4 columns) + 3 extra characters
```

The original column lengths are:

```text
Column 1: 3 characters
Column 2: 3 characters
Column 3: 3 characters
Column 4: 2 characters
```

This lets decryption restore the grid without inserting padding characters.

The `decrypt()` function is implemented in `decryption.py`.

## Project Structure

```text
columnar_transposition_cipher/
|
|-- main.py
|-- encryption.py
|-- decryption.py
|-- README.md
```

| File | Responsibility |
|---|---|
| `main.py` | Interactive menu for encryption and decryption |
| `encryption.py` | Encryption function and standalone CLI |
| `decryption.py` | Decryption function and standalone CLI |
| `README.md` | Algorithm explanation and usage guide |

## Requirements

- Python 3.9 or newer
- No third-party packages

The implementation uses only Python's standard library.

## Run the Project

Open a terminal in the project directory.

### Option 1: Run the combined program

```bash
python main.py
```

Choose `1` to encrypt, `2` to decrypt, or `3` to exit.

### Option 2: Run encryption independently

```bash
python encryption.py
```

Enter the plaintext and keyword when prompted.

### Option 3: Run decryption independently

```bash
python decryption.py
```

Enter the ciphertext and the same keyword that was used for encryption.

## Use the Modules in Your Own Code

The functions can also be imported into another Python file.

### Encryption

```python
from encryption import encrypt

ciphertext = encrypt("HELLO WORLD", "HACK")
print(ciphertext)
```

### Decryption

```python
from decryption import decrypt

plaintext = decrypt(ciphertext, "HACK")
print(plaintext)
```

### Round-trip example

```python
from encryption import encrypt
from decryption import decrypt

message = "Meet me at 9 PM."
key = "HACK"

ciphertext = encrypt(message, key)
recovered_message = decrypt(ciphertext, key)

print("Original: ", message)
print("Encrypted:", ciphertext)
print("Decrypted:", recovered_message)

assert recovered_message == message
```

## Implementation Notes

- **Spaces and punctuation:** preserved as ordinary characters.
- **Incomplete final row:** supported without padding.
- **Repeated keyword characters:** supported. If characters have equal sorting priority, their original left-to-right order is used.
- **Empty keyword:** rejected with a `ValueError`.
- **Empty message:** returns an empty string.
- **Case:** keyword sorting is case-insensitive; the original plaintext characters are not modified.
- **Unicode:** Python strings are processed as characters, so ordinary Unicode text can be handled.

## Limitations and Security

The Columnar Transposition Cipher only rearranges character positions. It does not provide modern cryptographic security.

- It does not hide character frequencies.
- Short messages can be vulnerable to analysis.
- A keyword is not a modern cryptographic key.
- Do not use this implementation for passwords, private messages, financial information, or production security.

Use it to study classical cryptography, matrix construction, sorting, indexing, and reversible transformations.

## Suggested Visual

Add a diagram that shows the same plaintext grid in two stages:

1. **Row-wise input:** plaintext characters are placed left to right across rows under the keyword `H A C K`.
2. **Column-wise output:** columns are highlighted in the reading order `2 -> 3 -> 1 -> 4`, then concatenated into ciphertext.

A clean, monochrome matrix diagram is ideal for a technical README. Label the original column positions and alphabetical ranks clearly. You can create it yourself or use the Columnar Transposition diagram in the GeeksforGeeks reference article, with appropriate attribution and a link to the source.

![Columnar Transposition Cipher process](assets/columnar-transposition-process.png)

## Reference

- [GeeksforGeeks - Columnar Transposition Cipher](https://www.geeksforgeeks.org/dsa/columnar-transposition-cipher/)

This project is an independent Python implementation of the algorithmic method described in the reference. It uses calculated column lengths rather than relying on a filler character, and it handles repeated keyword characters deterministically.

## License

No license is specified. Add a license file before publishing if you want to define how others may use, modify, and distribute this project.
