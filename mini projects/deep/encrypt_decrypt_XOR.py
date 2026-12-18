def xor_cipher(text, key):
    # repeat the key to match text length
    return "".join(
        chr(ord(c) ^ ord(key[i % len(key)]))
        for i, c in enumerate(text)
    )

msg = "hello"
key = "axe"

print("Original :", msg)
enc = xor_cipher(msg, key)
print("Encrypted:", repr(enc))   # repr → shows hidden chars
dec = xor_cipher(enc, key)       # same function, same key
print("Decrypted:", dec)
