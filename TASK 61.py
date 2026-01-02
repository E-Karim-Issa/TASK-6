import numpy as np 
A = np.array([10, 20, 30, 40, 50])
B = np.array([5, 4, 3, 2, 1])
print(A + B)
print(A - B)
print(A * B)
print(A / B)
print(A.min())
print(A.max())
print(A.mean())
R_dot=A@B
print(R_dot)
reshaped_A = A.reshape(  5,1  )
print(reshaped_A)
