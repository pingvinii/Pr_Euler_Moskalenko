sn=600851475143

lfm=0
i=2

while i<=sn:
    if sn % i == 0:
        while sn % i ==0:
            sn=sn // i
        lfm=i
    i+=1

print(lfm)


