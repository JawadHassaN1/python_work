# #initial guest list
# guest = ['Alice', 'Bob', 'Charlie' ]
# print(f"dear {guest[0]}, you are invited to dinner.")
# print(f"dear {guest[1]}, you are invited to dinner.")
# print(f"dear {guest[2]}, you are invited to dinner.")

# #one guest can't make it
# print(f"\ndear {guest[1]}, can't make it to dinner.")

# #replace guest with a new one
# guest[1] = "Mira"
# print(f"\ndear {guest[0]}, you are invited to dinner.")
# print(f"dear {guest[1]}, you are invited to dinner.")
# print(f"dear {guest[2]}, you are invited to dinner.")



#initial guest list
guest = ['Alice', 'Bob', 'Charlie' ]
print(f"dear {guest[0]}, you are invited to dinner.")
print(f"dear {guest[1]}, you are invited to dinner.")
print(f"dear {guest[2]}, you are invited to dinner.")


#one guest can't make it
print(f"\nsadly {guest[1]}, can't make it to dinner.")

#found a bigger table
print("\ndear guests! , I found a bigger table , so more people can come.")
#add new guests at beginning
guest.insert(0, 'David')

#insert in the middle
guest.insert(2, 'Mira')

#append at the end
guest.append('Eve')

print(f"\ndear {guest[0]}, you are invited to dinner.")
print(f"dear {guest[1]}, you are invited to dinner.")
print(f"dear {guest[2]}, you are invited to dinner.")
print(f"dear {guest[3]}, you are invited to dinner.")
print(f"dear {guest[4]}, you are invited to dinner.")
print(f"dear {guest[5]}, you are invited to dinner.")

#oh no, the new table won't arrive on time, can invite only two people for dinner
print("\nsadly, new dinner table won't arrive on time, can invite only two people for dinner.")
print("i can only invite two people for dinner. \n")

#pop until only two names left in the list
pooped_guest = guest.pop()
print(f"sorry {pooped_guest}, can't invite you to dinner.")

pooped_guest = guest.pop()
print(f"sorry {pooped_guest}, can't invite you to dinner.")

pooped_guest = guest.pop()
print(f"sorry {pooped_guest}, can't invite you to dinner.")

pooped_guest = guest.pop()
print(f"sorry {pooped_guest}, can't invite you to dinner.")

#now only 2 left > confirn they are still invited
print(f"\ndear {guest[0]}, you are still invited to dinner.")
print(f"dear {guest[1]}, you are still invited to dinner.")

#remove last two names from the list
del guest[0]
del guest[0]

#show empty list
print("\nFinal guest list:", guest)
#show number of people invited to dinner
print(f"I am inviting {len(guest)} people to dinner.")
