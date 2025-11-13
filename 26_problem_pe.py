def division(div):
    numeral=[]
    remainders=[]
    num = 10

    while num < div:
        num *= 10
        numeral.append(0)

    while True:
        digit = num // div
        num = num % div
        if num == 0:
            return 0
        if num in remainders:
            return len(remainders)
        else:
            numeral.append(digit)
            remainders.append(num)
            num *= 10

largest_denom=0
largest_sequence=0

for denominator in range(3, 1000, 2):
    cycle = division(denominator)
    if cycle > largest_sequence:
        largest_sequence = cycle
        largest_denom = denominator

print(largest_denom, largest_sequence)






