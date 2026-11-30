a = int(input("Enter Marks in Mathematics: "))

if a >= 90 and a <= 100:
    print("Grade: O")
elif a >= 80 and a <= 89:
    print("Grade: A+")
elif a >= 70 and a <= 79:
    print("Grade: A")
elif a >= 60 and a <= 69:
    print("Grade: B")
elif a >= 50 and a <= 59:
    print("Grade: C")
elif a >= 40 and a <= 49:
    print("Grade: P")
else:
    print("Grade: F")