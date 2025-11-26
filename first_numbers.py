for value in range (1, 11):
    print(value)


number = list(range(1, 11))
print(number)



#even numbers
even_numbers = list(range(2, 21, 2))
print(even_numbers) 

# square numbers

squares = []
for value in range (1, 11):
    square = value ** 2
    squares.append(square)

print(squares)


# more efficient way to write the same code
squares = []
for value in range (1, 11):
    squares.append(value ** 2)

print(squares)


#simple statistics with a list of numbers

digits = [1, 2, 3, 4, 5, 6, 7, 8, 9, 0]
print(min(digits))

print(max(digits))

print(sum(digits))

# list comprehension
squares = [value**2 for value in range(1, 11)]
print(squares)