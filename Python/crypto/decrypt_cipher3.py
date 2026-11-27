cipher_text = "SJ FSG HDKKRKS LQSJO BKPFZVV PFRV GHFZ GJGGP"
plain_alphabet = "abcdefghijklmnopqrstuvwxyz"
cipher_alphabet_1 = "FZBVKIXAYMEPLSDHJORGNCUTW"
cipher_alphabet_2 = "GOXBFWTHQILAPZJDESVYCRKUHN"

def build_decoder(cipher_alphabet):
    decoder = {}
    for plain, cipher in zip(plain_alphabet, cipher_alphabet):
        if cipher not in decoder:
            decoder[cipher] = plain
    return decoder


decoder_1 = build_decoder(cipher_alphabet_1)
decoder_2 = build_decoder(cipher_alphabet_2)

plain_text = ""
letter_index = 0

for char in cipher_text:
    if char == " ":
        plain_text += " "
        continue

    # Even letter positions use alphabet 1, odd positions use alphabet 2.
    decoder = decoder_1 if letter_index % 2 == 0 else decoder_2
    plain_text += decoder.get(char, "?")
    letter_index += 1

print(plain_text.upper())
