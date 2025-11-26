# #slicing a list
# players = ['charles', 'martina', 'michael', 'florence', 'eli']
# print(players[2:]) #prints first three players


# #looping through a slice

# print("Here are the first three players on my team:")
# for player in players[:3]:
#     print(player.title())


# copying a list

# my_foods = ['pizza', 'falafel', 'carrot cake']
# friend_foods = my_foods[:]


# print("My favorite foods are:")
# print(my_foods)


# print("\nMy friends's favorite foods are:")
# print(friend_foods)


# #proving that we have two separate lists

my_foods = ['pizza', 'falafel', 'carrot cake']

friend_foods = my_foods

my_foods.append('cannoli')
friend_foods.append('ice cream')

print("My favorite foods are:")
for food in my_foods:
    print(food)


print("\nMy friends's favorite foods are:")
for food in friend_foods:
    print(food)


