import re

text = input("Enter a string: ")

print("\nOriginal String:", text)
print("Length of String:", len(text))
print("Uppercase:", text.upper())
print("Lowercase:", text.lower())
print("First Character:", text[0:1])
print("Last Character:", text[-1:])

if re.fullmatch("[a-zA-Z0-9]+", text):
    print("String contains only letters and numbers.")
else:
    print("String contains special characters or spaces.")