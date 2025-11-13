a = [1] * 2000001
a[0] = 0
a[1] = 0
p=0

for i in range(2000000):
    if a[i]:
        p+=i
        for j in range(i*i, 2000001, i):
            a[j]=0
print(p)