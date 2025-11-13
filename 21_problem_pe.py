c=0
for i in range(1,10000):
    k=0
    n=0
    j=1
    while j < i:
        if i % j == 0:
            k += j
        j += 1
    j = 1
    while j < k:
        if k % j == 0:
            n += j
        j += 1
    if i == n and i != k:
        c += i
print(c)