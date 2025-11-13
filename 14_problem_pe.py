all_n=[0,1,2]

for i in range(3, 1000001):
    k=0
    j=i
    while j>(len(all_n)-1):
        if j%2==0:
            j=j//2
            k+=1
        else:
            j=j*3+1
            k+=1
    all_n.append(k+all_n[j])
print(all_n.index(max(all_n)))