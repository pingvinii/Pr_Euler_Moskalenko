from datetime import date

st= 1901
end= 2000
k = 0

for y in range(st, end + 1):
    for m in range(1, 13):
        if date(y, m, 1).weekday() == 6:
            k += 1
print(k)