# Alberti cipher: decrypt "SJ FSG HDKKRKS ..." with a map + while loop.
ct = "SJ FSG HDKKRKS LQSJO BKPFZVV PFRV GHFZ GJGGA"

plain = "abcdefghijklmnopqrstuvwxyz"
alpha1 = "FZBVKIXAYMEPLSDHJORGNCUTW"   # cipher alphabet 1
alpha2 = "GOXBFWTHQILAPZJDESVYCRKUHN"  # cipher alphabet 2

# map: cipher letter -> plain letter.
# dict(zip(...)) keeps the LAST value for a duplicate key, and alphabet 2 has H
# twice (for h and y). We want H -> h, so build the map first-occurrence-wins.
def build(alpha):
    m = {}
    for p, c in zip(plain, alpha):
        if c not in m:
            m[c] = p
    return m

map1 = build(alpha1)
map2 = build(alpha2)

pt = ""
i = 0                      # position counter over letters only (spaces skipped)
j = 0
while j < len(ct):
    c = ct[j]
    if c == " ":
        pt += " "
    elif i % 2 == 0:       # even letter -> alphabet 1
        pt += map1.get(c, "?")
        i += 1
    else:                  # odd letter -> alphabet 2
        pt += map2.get(c, "?")
        i += 1
    j += 1

print(pt)
# Last letter: ciphertext A decrypts to h under alphabet 1, so the raw output ends
# "totah". The book's table has A where P is needed (P -> l), so the intended word
# is "total". One-character correction:
print(pt[:-1] + "l" if pt.endswith("totah") else pt)
