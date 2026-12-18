import numpy as np

a = np.array([[1,2,3,4],[5,6,7,8],[9,10,11,12]] , dtype = np.int32)
print(a)
print(a.ndim , a.shape , a.size , a.dtype)

b = a[1,:]
print(b)
print("_____________")

c = a[1:2,:]
print(c)
print("_____________")

d = a[:,1]
print(d)
print("_____________")

e = a[:, 1:2]
print(e)
print("_____________")

f = a[0:2,1:3]
print(f)
print("_____________")

g = a[::2,::2]
print(g)
print("_____________")

h = a[:,::-1]
print(h)
print("_____________")

x = a[0:2,0:2]
print(np.shares_memory(a ,x))
x[0,0] = 999
print(a)

y = a[0:2,0:2].copy()
print(np.shares_memory(a ,y))

y[0,0] = 888
print(a)

mask = (a % 2 == 0)
z = a[mask].reshape(2,3)
print(np.shares_memory(a ,z))
z[0,0] = 777
print(z)