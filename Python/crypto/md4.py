from Crypto.Hash import MD4

def md4(text):
    return MD4.new(text.encode()).hexdigest()

# Hash A and B
a = md4("A")
b = md4("B")

print("MD4 of A:", a)
print("MD4 of B:", b)

# Try predicting C using the beginning of A and B
prediction = b[:16] + a[16:]

print("\nPredicted MD4 of C:", prediction)

# Calculate actual hash of C
actual = md4("C")

print("Actual MD4 of C:   ", actual)

# Compare results
if prediction == actual:
    print("\nPrediction was correct!")
else:
    print("\nPrediction was wrong!")
    print("MD4 hashes do not follow a simple pattern.")