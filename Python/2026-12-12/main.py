a = "Hi,My name is Andy from Anhui Province!Nice to meet you!QWQ"

b = {}

for bits in a:
    if bits in b:
        b[bits] += 1
    else:
        b[bits] = 1

print(b)