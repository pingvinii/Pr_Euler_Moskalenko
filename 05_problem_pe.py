a=[]
c=1

for i in range(1,21):
    a.append(i)

for i in range(20):
    for j in range(i):
        if a[i] % a[j] == 0:
            a[i] = a[i] // a[j]

for i in range(20):
    c = c * a[i]

print(c)