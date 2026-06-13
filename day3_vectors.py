import numpy as np
q0=np.array([1,0])
q1=np.array([0,1])
print("Qubit 0:", q0)
print("Qubit 1:", q1)
v1=np.array([2,3])
v2=np.array([4,5])
result = v1 + v2
print("Addition:", result)
print("Scaled:", 2 * result)

##Challange
import numpy as np
v1=np.array([1,2,3])
v2=np.array([4,5,6])
result=v1 + v2
print("Addition:", result)
print("Scaled:", 3 * result)
print("Answer:", 3 * result)