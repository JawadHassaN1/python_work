# five place i would like to visit
places = ['turkey' , 'greece', 'russia' , 'egypt' , 'saudi arabia']
# print(places)

# sorting it temporarily
print("/nHere is the sorted list:")
print(sorted(places))

# print original list
print("\nHere is the original list:")
print(places)

#sorting reverse temporarily
print("\nHere is the reverse sorted list:")
print(sorted(places, reverse=True))

# print original list
print("\nHere is the original list again:")
print(places) 

# reverse the order of the list 
places.reverse()
print(places)

# reverse the order of the list again
places.reverse()
print(places)

# sort the list permanently
places.sort()   
print(places)

# sort the list permanently in reverse alphabetical order
places.sort(reverse=True)   
print(places)