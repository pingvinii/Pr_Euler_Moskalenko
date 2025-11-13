lim = 1_000_000
c = 0

for n in range(2, lim):
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            break
    else:
        s = str(n)
        circular = True
        for i in range(len(s)):
            t = int(s[i:] + s[:i])
            print(t)
            for j in range(2, int(t**0.5) + 1):
                if t % j == 0:
                    circular = False
                    break
            if not circular:
                break
        if circular:
            c += 1

print(c)