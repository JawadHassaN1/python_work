# # adding several lines to the end of the program

my_foods = ['pizza', 'falafel', 'carrot cake']

friend_foods = my_foods[:]


my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
print(my_foods)


print("\nMy friends's favorite foods are:")
print(friend_foods)

# adding several lines to the end of the program

message = "the first three items in the list are:"
print(message)
print(my_foods[:3]) 

message = "three items from the middle of the list are:"
print(message)          
print(my_foods[1:4])

message = "the last three items in the list are:"
print(message)
print(my_foods[-3:])


# 4.1 again making a copy of a list of pizzas 

pizzas = [ 'pepperoni', 'mushrooms', 'green peppers', 'extra cheese' ]
friends_pizzas = pizzas[:]

pizzas.append('bbq chicken')
friends_pizzas.append('pineapple')
print(friends_pizzas)


print("My favorite pizzas are:")
for pizza in pizzas:
    print(pizza)

print("\nMy friend's favorite pizzas are:")
for pizza in pizzas:
    print(pizza)


