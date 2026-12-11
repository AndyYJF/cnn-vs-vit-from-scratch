a = [1,3,5,7,4,32,5754,6243,5536,43,555,2,56,43224,6,435,-11,0,333,]

for i in range(len(a)-1):
    for j in range(len(a)-i-1):
        if a[j] > a[j+1]:
            a[j] , a[j+1] = a[j+1] , a[j]
print(a)