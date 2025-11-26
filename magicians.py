# loops

magicians = ['alice', 'bob', 'carol']
for magician in magicians:
   print(magician)

# loops witht title case and message
magicians = ['alice', 'bob', 'carol']
for magician in magicians:
    print(f"{magician.title()}, that was a great trick!")

# adding a message after the loop
    print(f"I cant wait to see your next trick, {magician.title()}.\n")

# summarizing the loop
print("Thank you, everyone. That was a great magic show!") 


# # better way to start a for loop
# cities = ['new york', 'los angeles', 'chicago']
# for city in cities:
#     print(city.title())

# # adding a message to the loop
# cities = ['new york', 'los angeles', 'chicago']
# for city in cities:
#     print(f"{city.title()}, is a great city!")