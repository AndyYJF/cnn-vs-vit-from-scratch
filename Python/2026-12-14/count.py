a11 = [-1,3,455,3333,0,2222,34,666,222]

def avar(a1):
    ava = 0
    for x in range(len(a1)):
        ava += a1[x]
    ava = ava / len(a1)
    print(ava)

def max1(a1):
    max11 = a1[0]
    for x in range(1,len(a1)-1):
        if a1[x] > max11:
            max11 = a1[x]
    print(max11)

avar(a11)
max1(a11)