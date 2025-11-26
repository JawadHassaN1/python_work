# # writing a series of conditional tests
# car = 'subaru'
# print("Is car == 'subaru'? I predict True.")    
# print(car == 'subaru')  # True


# print("\nIs car == 'audi'? I predict False.")
# print(car == 'audi')  # False


# # creating at least 10 tests. 5 test True and 5 test False.

# # 1st true
# fruit = 'apple'
# print("\nIs fruit == 'apple'? I predict True.") 
# print(fruit == 'apple')  # True


# # 2nd true

# hotel = 'marriott'
# print("\nIs hotel == 'marriott'? I predict True.")
# print(hotel == 'marriott')  # True

# # 3rd true
# color ='blue'
# print("\nIs color == 'blue'? I predict True.")
# print(color == 'blue')

# # 4th true
# friend = 'john'
# print("\nIs friend == 'john'? I predict True.")
# print(friend == 'john')

# # 5th true  
# city = 'paris'
# print("\nIs city == 'paris'? I predict True.")
# print(city == 'paris')

# # 1st false
# animal = 'dog'  
# print("\nIs animal == 'cat'? I predict False.")
# print(animal == 'cat')  # False

# # 2nd false 
# vehicle = 'car'
# print("\nIs vehicle == 'bike'? I predict False.")       
# print(vehicle == 'bike')  # False

# # 3rd false

# season = 'summer'   
# print("\nIs season == 'winter'? I predict False.")
# print(season == 'winter')  # False

# # 4th false
# drink = 'coffee'
# print("\nIs drink == 'tea'? I predict False.")
# print(drink == 'tea')  # False


# # 5th false 
# sport = 'football'
# print("\nIs sport == 'hockey'? I predict False.")
# print(sport == "hockey")


# # More tests


# #  tests for equality with strings.

# # test 1 true
# place = 'beach'
# place == 'beach'  # True
# print("\nIs place == 'beach'? I predict True.")
# print(place == 'beach') 

# # test 2 false

# meuseum = 'louvre'
# meuseum == 'metropolitan'
# print("\nIs meuseum == 'metropolitian'? I predict False.")
# print(meuseum == 'metropolitan')


# # tests for inequality with strings.

# # test 1 false

# request_pizza = 'pepperoni'

# if request_pizza != 'mushrooms':
#    print("hold the mushrooms")

# # test 2 true
# requested_drink = 'cola'

# if requested_drink != 'water':
#     print("serve cola")


# # tests using the lower() method. 

# # test 1 using lower method

# city_name = 'London'
# city_name.lower() == 'london'  # True
# print(city_name.lower() == 'london')


# # test 2  false using lower method
# country_name = 'Canada'
# country_name.lower() == 'usa'  # False
# print(country_name.lower() == 'usa')




# # numerical tests inovling equality and inequality, greater than and  less than, greater than or equal to, and less than or equal to.

# # test 1 equality true
# age = 25
# age == 25
# print("\nIs age == 25? I predict True.")
# print(age == 25)


# # test 2 inequality false
# height = 180
# height == 170
# print("\nIs height ==170? I predict False.")
# print(height == 170)

# # test 3 greater than true
# score = 90
# score > 80
# print("\nIs score > 80? I predict True.")
# print(score > 80)


# # test 4 greater than false
# weight = 70
# weight > 80
# print("\nIs weight > 80? I predict False.")
# print(weight > 80)


# # test 5 less than , true
# height = 160
# height < 170
# print("\nIs height < 170? I predict True.")
# print(height < 170)


# # test 6 less than , false
# temperature = 30
# temperature < 20
# print("\nIs temperature < 20? I predict False.")    
# print(temperature < 20)


# # test 7 greater than or equal to, true
# income = 5000
# income >= 4000
# print("\nIs income >= 4000? I predict True.")
# print(income >= 4000)

# # test 8 greater than or equal to, false

# cost = 100
# cost >= 150
# print("\nIs cost >= 150? I predict False.")
# print(cost >= 150)


# # test 9 less than or equal to, true

# age = 18
# age <= 18
# print("\nIs age <= 18? I predict True.")
# print(age <= 18)

# # test 10 less than or equal to, false
# speed = 120
# speed <= 100
# print("\nIs speed <= 100? I predict False.")    
# print(speed <= 100)

# #  tests using the and keyword and tests using the or keyword. 


# # test 1 using and keyword true

# number_0 = 10
# number_1 = 20
# if number_0 >= 5 and number_1 <=25:
#     print("Both conditions are true")


# # test 2 using and keyword false

# number_3 = 30 
# number_2 = 15
# if number_3 <= 40 and number_2 <= 20:
#     print("Both conditions are false")


# # test 3 using or keyword true
# number_4 = 50
# number_5 = 60
# if number_4 >= 40 or number_5 <= 50:
#     print("At least one condition is true")


# # test 4 using or keyword false
# number_6 = 70
# number_7 = 80
# if number_6 <= 60 or number_7 <= 70:
#     print("Both conditions are false")

# test whether item is in a list.

# test 1 item is in a list , true

bikes_favourite = ['trek', 'cannondale', 'redline', 'specialized']
'redline' in bikes_favourite
print('redline' in bikes_favourite)


# test whether item is not in a list.

bikes_favourite = ['trek', 'cannondale', 'redline', 'specialized']
'giant' in bikes_favourite
print('giant' in bikes_favourite)