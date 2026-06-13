##Part-1: Variables 
name = "Your Name"
age = 23

print(name)
print(age)
##Part-2: Data Types
name = "Your Name" # String
age = 23 # Integer
height = 5.9 # Float
is_student = True # Boolean
print(name)
print(age)
print(height)
print(is_student)
##Part-3: Lists
favorite_languages = ["Python", "JavaScript", "C++"]
print(favorite_languages)
qubits = [0, 1, 0, 1]
print(qubits)
print(qubits[0])
print(qubits[-1])
##Part-4: Loops
for i in range(5):
    print(i)
##---------
states = [0,1,0,1]
for state in states:
    print(state)
##part-5: Functions
def square(x):
    return x*x
print(square(5))
##---------
def greet(name):
    print("Hello", name)
greet("Quantum Learner")

##part-6:Test numpy
import numpy as np
arr = np.array([1,2,3])
print(arr)