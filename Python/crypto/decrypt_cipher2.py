# Caesar Cipher 2 - modified alphabet brute force with a while loop
cipher_text = "EZ9YLPNLFDAABEL9AILMNL7Z1FL17V96LMPLD423FL17V96LMQLYZ1Z9YL749LMLEBK"

cipher_alphabet = "ABCDEFGHIJKLMNOPQRSTUVWXYZ123456789"   # A-Z then digits 1-9
plain_alphabet  = "ABCDEFGHIJKLMNOPQRSTUVWXY 123456789"  # A-Y, then space, then digits 1-9

size = len(plain_alphabet)  # 35 characters

shift = 0
while shift < size:
    decoded = ""
    for ch in cipher_text:
        idx = cipher_alphabet.index(ch)
        decoded += plain_alphabet[(idx - shift) % size]
    print(f"Shift {shift}: {decoded}")
    shift += 1