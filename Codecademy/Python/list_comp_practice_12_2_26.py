# Your code below:
single_digits = range(10)

squares = []

for num in single_digits:
  print(num)
  num = num ** 2
  squares.append(num)
print(squares)

cubes = [i ** 3 for i in single_digits]
print(cubes)
