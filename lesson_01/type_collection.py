
fruits = ["apple", "banana", "cherry"]
print(fruits)
numbers = [1, 2, 3, 4, 5]
print(numbers)
mix = ["apple", "banana", 1, 4, True, False, None, 56.7]
print(mix)

empty = []
print(empty)
print("Length mix: ", len(mix))
print(mix[4])
print(mix[-1])
print(mix[::-1])

mix[1] = "banana"
print(mix)
mix.append("cherry")
print(mix)
mix.insert(1, "apple")
print(mix)
mix.remove("banana")
print(mix)

degrees = [1, 2, 3]
print(degrees)
print(sorted(degrees))
print(sorted(degrees, reverse=True))
print(min(degrees), max(degrees), sum(degrees))
print("56 in list? ", 56 in degrees)

degrees.sort()
print(degrees)

for fruit in fruits:
    print("I have in my basket: ", fruit)

for index, degree in enumerate(degrees, start=1):
    print(f"{index}: {degree}")

