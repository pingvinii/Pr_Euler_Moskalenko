m=[]
for a in range(2,101):
    for b in range(2,101):
        m.append(a**b)
m.sort()

c=0
for i in range(len(m)-1):
    if m[i] == (m[i+1]):
        c = c+1
    #print(m[i], m[i+1], c)
print(len(m)-c)