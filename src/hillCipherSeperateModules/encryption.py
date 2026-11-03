def get_key():
    n = int(input("Matrix size: "))
    key = []
    for i in range(n):
        key.append([int(x) for x in input("Row " + str(i + 1) + ": ").split()])
    return key


def encrypt(text, key):
    n = len(key)
    text = "".join(c for c in text.upper() if c.isalpha())

    while len(text) % n != 0:
        text += "X"

    result = ""
    for i in range(0, len(text), n):
        block = [ord(c) - 65 for c in text[i:i + n]]
        for col in range(n):
            total = sum(block[row] * key[row][col] for row in range(n))
            result += chr(total % 26 + 65)
    return result


if __name__ == "__main__":
    key = get_key()
    message = input("Enter your message: ")
    print("Encrypted:", encrypt(message, key))
