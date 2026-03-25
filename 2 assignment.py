def calculate(a, b):
    return a + b, a * b   # tuple return karega

result = calculate(5, 3)

print("Sum:", result[0])
print("Product:", result[1])