#3.10 Every function
 #make a list
cities = ['new york', 'boston', 'chicago', 'miami', 'san francisco', 'los angeles']
# print the original list
print("Original list:")
print(cities)

# append() function to add a new city to the end of the list
cities.append('seattle')
print("\nAfter append :")
print(cities)

# insert() function to add a new city at a specific position
cities.insert(2, 'atlanta')
print("\nAfter insert at position 2 :")
print(cities)

# del to delete by index
del cities[3]
print("\nAfter deleting index 3 :")
print(cities)

#pop() to remove and return the last item
popped_city = cities.pop()
print(f"\nAfter pop: removed {popped_city}")
print(cities)


# remove() to delete by value

cities.remove('boston')
print("n\After removing 'boston':")
print(cities) 

#sorted () temporary alphabetical sort
print("\nSorted temporarily:")
print(sorted(cities))

# sorted (reverse=True) to temporary alphabetical  sort
print("\nSorted temporarily in reverse:")
print(sorted(cities, reverse=True))


#sort() to permanent alphabetical sort
cities.sort()
print("\nAfter permanent sort:")
print(cities)


#sorted (reverse=true) to permanent reverse sort
cities.sort(reverse=True)   
print("\nAfter permanent reverse sort:")
print(cities)

#reverse() to flip current order
cities.reverse()
print("\nAfter reversing():")
print(cities)

# len() to number of items in list
print(f"\nNumber of cities in the list: {len(cities)}")