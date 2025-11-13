a=1
k=0
for i in range(1,101):
    a=a*i
m=str(a)
for i in range(len(m)):
    k = k + int(m[i])
print(k)