i=999*999
bp=[]
m=0

while i>10000:
    if i<100000:
        if i//10000 == i%10 and i//1000%10 == i%100//10:
            bp.append(i)
    else:
        if i//100000 == i%10 and i//10000%10 == i%100//10 and i//1000%10 == i//100%10:
            bp.append(i)
    i-=1

for i in range(len(bp)):
    for j in range(999,100,-1):
        if bp[i]%j==0 and bp[i]//j < 1000 and bp[i]//j >=100:
            print(j,bp[i]//j)      #У відповіді ми отримаємо дубльовані числа, але у різному порядку
            m=1
    if m==1:
        break