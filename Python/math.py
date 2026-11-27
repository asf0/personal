sum = 0
for i in range(9):
    sum += (2**(i+1) -2**i)
#print(sum)

sum1 = 0
for j in range(9):
    sum1 += (1 + (-1)**(j))
#print(sum1)

total = 0
for i in range(0, 4):      # Outer loop (runs 4 times)
    for j in range(0, 3):  # Inner loop (runs 3 times for EACH i)
        total += 3*i + 2*j     # The term (i*j) is added to the sum
print(total)

total1 = 1
for i in range(1, 99):
    total1 *= (-1)**i
#print(total1)
