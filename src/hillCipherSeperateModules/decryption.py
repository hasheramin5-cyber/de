def get_key():
    n = int(input("Matrix size: "))
    key = []
    for i in range(n):
        key.append([int(x) for x in input("Row " + str(i + 1) + ": ").split()])
    return key


def minor(m, i, j):
    return [row[:j] + row[j + 1:] for k, row in enumerate(m) if k != i]


def det(m):
    if len(m) == 1:
        return m[0][0]
    return sum((-1) ** j * m[0][j] * det(minor(m, 0, j)) for j in range(len(m)))


def inverse(key):
    n = len(key)
    inv_det = pow(det(key) % 26, -1, 26)
    return [[(-1) ** (i + j) * det(minor(key, j, i)) * inv_det % 26
             for j in range(n)] for i in range(n)]


def decrypt(text, key):
    n = len(key)
    inv_key = inverse(key)
    text = "".join(c for c in text.upper() if c.isalpha())

    result = ""
    for i in range(0, len(text), n):
        block = [ord(c) - 65 for c in text[i:i + n]]
        for col in range(n):
            total = sum(block[row] * inv_key[row][col] for row in range(n))
            result += chr(total % 26 + 65)
    return result


if __name__ == "__main__":
    key = get_key()
    secret = input("Enter encrypted text: ")
    print("Decrypted:", decrypt(secret, key))
