from math import factorial

c=0
for i in range(3,1000000):
    if i<10:
        num = factorial(i)
    if i>= 10 and i < 100:
        num = factorial(i//10) + factorial(i%10)
    if i >=100 and i < 1000:
        num =factorial(i//100) + factorial(i//10%10)+factorial(i%10)
    if i >=1000 and i < 10000:
        num =factorial(i//1000) + factorial(i // 100%10) + factorial(i // 10 % 10) + factorial(i % 10)
    if i >=10000 and i < 100000:
        num=factorial(i//10000)+factorial(i//1000%10)+factorial(i//100%10)+factorial(i//10%10)+factorial(i%10)
    if i >=100000:
        num = factorial(i//100000)+ factorial(i // 10000%10) + factorial(i // 1000 % 10) + factorial(i // 100 % 10) + factorial(i // 10 % 10) + factorial(i % 10)
    if num == i:
        c+= i
print(c)