a=int(input("side of triangle:"))
b=int(input("side of triangle:"))
c=int(input("side of triangle:"))
x,y,z = sorted([a, b, c])
if z== x + y:
    print("The triangle is a right-angled triangle.")
else:
    print("The triangle is not a right-angled triangle.")
