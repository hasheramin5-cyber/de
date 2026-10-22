# Hill Cipher Method

The **Hill Cipher** is a polyalphabetic substitution cipher based on **linear algebra**. It uses a d × d matrix as an encryption key, multiplying it by a plaintext vector to produce ciphertext.

Because it encrypts blocks of letters simultaneously, it is significantly harder to break using basic frequency analysis than single-letter ciphers.

---

## 1. How the Method Works

### Step A: Letter-to-Number Mapping

Before doing any math, every letter of the alphabet is assigned a numerical value from **0 to 25**:

* `A` = 0, `B` = 1, `C` = 2, ..., `Z` = 25.

### Step B: The Key Matrix (K)

* You choose a secret square matrix of size d × d (usually 2 × 2 or 3 × 3) to act as the **Key**.
* **Crucial Rule:** The key matrix *must* be invertible modulo 26, meaning its determinant must not be 0 and must share no common factors with 26 (except 1).

### Step C: Encryption Formula

1. Split the plaintext into blocks of size d (vectors).
2. Multiply the Key matrix (K) by the Plaintext vector (P).
3. Take the result **modulo 26** to get the Ciphertext vector (C).

\[{\color{red}\mathbf{C}} = \left( {\color{blue}K} \times {\color{teal}\mathbf{P}} \right) \pmod{{\color{magenta}26}}\]

---

## 2. Complete 2 × 2 Example

### Matrix Generation

* **Secret Key Word:** `GYBN`
* Convert to numbers: `G=6`, `Y=24`, `B=1`, `N=13`
* **Key Matrix (K):**
\[{\color{blue}K} = \begin{pmatrix} {\color{blue}6} & {\color{blue}24} \\ {\color{blue}1} & {\color{blue}13} \end{pmatrix}\]

### Message Preparation

* **Plaintext:** `ACT`
* Since our matrix is 2 × 2, we need an even number of letters. We pad it with `X` (value 23).
* **Padded Plaintext:** `ACTX`
* Split into 2 × 1 vectors:
\[{\color{teal}\mathbf{P_1}} = \begin{pmatrix} {\color{teal}\text{A}} \\ {\color{teal}\text{C}} \end{pmatrix} = \begin{pmatrix} {\color{teal}0} \\ {\color{teal}2} \end{pmatrix}, \quad {\color{teal}\mathbf{P_2}} = \begin{pmatrix} {\color{teal}\text{T}} \\ {\color{teal}\text{X}} \end{pmatrix} = \begin{pmatrix} {\color{teal}19} \\ {\color{teal}23} \end{pmatrix}\]

---

## 3. Step-by-Step Encryption

### Block 1: `AC`

Multiply the Key matrix by the first plaintext vector:
\[{\color{red}\mathbf{C_1}} = \begin{pmatrix} {\color{blue}6} & {\color{blue}24} \\ {\color{blue}1} & {\color{blue}13} \end{pmatrix} \begin{pmatrix} {\color{teal}0} \\ {\color{teal}2} \end{pmatrix} = \begin{pmatrix} ({\color{blue}6} \times {\color{teal}0}) + ({\color{blue}24} \times {\color{teal}2}) \\ ({\color{blue}1} \times {\color{teal}0}) + ({\color{blue}13} \times {\color{teal}2}) \end{pmatrix} = \begin{pmatrix} 48 \\ 26 \end{pmatrix}\]

Apply modulo 26 to get the final coordinates and text:
\[{\color{red}\mathbf{C_1}} = \begin{pmatrix} 48 \pmod{{\color{magenta}26}} \\ 26 \pmod{{\color{magenta}26}} \end{pmatrix} = \begin{pmatrix} {\color{red}22} \\ {\color{red}0} \end{pmatrix} \implies {\color{red}\mathbf{C_1}} = \begin{pmatrix} {\color{red}\text{W}} \\ {\color{red}\text{A}} \end{pmatrix}\]

### Block 2: `TX`

Multiply the Key matrix by the second plaintext vector:
\[{\color{red}\mathbf{C_2}} = \begin{pmatrix} {\color{blue}6} & {\color{blue}24} \\ {\color{blue}1} & {\color{blue}13} \end{pmatrix} \begin{pmatrix} {\color{teal}19} \\ {\color{teal}23} \end{pmatrix} = \begin{pmatrix} ({\color{blue}6} \times {\color{teal}19}) + ({\color{blue}24} \times {\color{teal}23}) \\ ({\color{blue}1} \times {\color{teal}19}) + ({\color{blue}13} \times {\color{teal}23}) \end{pmatrix} = \begin{pmatrix} 666 \\ 318 \end{pmatrix}\]

Apply modulo 26 to find the ciphertext characters:
\[{\color{red}\mathbf{C_2}} = \begin{pmatrix} 666 \pmod{{\color{magenta}26}} \\ 318 \pmod{{\color{magenta}26}} \end{pmatrix} = \begin{pmatrix} {\color{red}16} \\ {\color{red}6} \end{pmatrix} \implies {\color{red}\mathbf{C_2}} = \begin{pmatrix} {\color{red}\text{Q}} \\ {\color{red}\text{G}} \end{pmatrix}\]

**Final Ciphertext:** `WAQG`
