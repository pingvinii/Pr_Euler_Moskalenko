a = [1] * 1000001
a[0] = 0
a[1] = 0
p=[]

for i in range(1000000):
    if a[i]:
        p.append(i)
        if len(p)>10001:
            break
        for j in range(i*i, 1000001, i):
            a[j]=0
print(p[10000])