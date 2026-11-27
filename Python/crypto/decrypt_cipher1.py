# Caesar Cipher 1 - decrypt by trying the standard A-Z alphabet
cipher_text = "KYV UZWWVIVETV SVKNVVE R IVGLSCZT REU VDGZIV ZJ KYV CFPRCKP FW FEV'J RIDP"

def decrypt_caesar(text, shift):
    result = ""
    for ch in text:
        if 'A' <= ch <= 'Z':
            result += chr((ord(ch) - ord('A') - shift) % 26 + ord('A'))
        else:
            result += ch  # preserve spaces and punctuation
    return result

# Find the shift that decodes the message
for shift in range(26):
    decoded = decrypt_caesar(cipher_text, shift)
    if "THE" in decoded:  # quick sanity check for English
        print(f"Shift {shift}: {decoded}")