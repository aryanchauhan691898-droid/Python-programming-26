import numpy as np

r = int(input("Enter number of rows: "))
c = int(input("Enter number of columns: "))

print("Enter elements of first matrix:")
A = []

for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    A.append(row)

print("Enter elements of second matrix:")
B = []

for i in range(r):
    row = []
    for j in range(c):
        row.append(int(input()))
    B.append(row)

A = np.array(A)
B = np.array(B)

C = A + B

print("First Matrix:\t")
print(A)

print("Second Matrix:\t")
print(B)

print("Addition of Matrices:")
print(C)