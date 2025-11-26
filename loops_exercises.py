# # 4.3 using loop to print the number from 1 to 20.

# for value in range (1, 21):
#     print(value)



# # make a list from 1 to 1m. using for loop to print the number.
# million_number = list(range(1, 1000001))
# print(million_number)


# # summing a million

# digits = list(range(1, 1000001))
# print(min(digits))

# print(max(digits))

# print(sum(digits))

#using range() to make a list of odd numbers from 1 to 20

# odd_numbers = list(range(1, 21 , 2))
# print(odd_numbers)


# #making a list of multiples of 3 to 30

# multiples_of_three = list(range(3, 31, 3)) 
# for num in multiples_of_three:
#     print(num)


#making a list of the first 10 cubes
cubes = []
for num in range(1 , 11):
    cubes.append(num**3)


for cube in cubes:
    print(cube)


# cubes comprehension
cubes = [num**3 for num in range(1, 11)]
print(cubes)