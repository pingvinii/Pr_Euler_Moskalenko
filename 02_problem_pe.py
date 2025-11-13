def next_n_f():
    m = n_f[c] + n_f[c + 1]
    return m

n_f = [0,1]
c = 0
ans = 0

while next_n_f()<4000000:
    n_f.append(next_n_f())
    c+=1

for i in range(len(n_f)):
    if n_f[i] %2 == 0:
        ans+=n_f[i]
print(ans)
