st=1
j=2
k=1
all_triangle=[1]
while k<=500:
    all_triangle.append(all_triangle[-1]+j)
    j+=1
    i = 2
    k = 1

    sn = all_triangle[-1]


    while i <= sn**0.5:
        if sn % i == 0:
            k += 1
        i += 1
    k*=2
print(all_triangle[-1],j,k)            #Число, його номер та кількість дільников