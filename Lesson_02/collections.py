# ============== tuple ==============
point = (10, 20)
print(point)
print(type(point))
single = (10,)
print(single)
print(type(single))
another_tuple = 1, 2, 3
print(another_tuple)
print(type(another_tuple))
print(type(10))

print(point[0])
print(point[-1])
print(len(point))

# point[1] = 2  ошибка, кортеж(tuple) неизменяемый
x, y = point
print(f"x = {x}, y = {y}")


def min_max(values):
    return min(values), max(values)


low, high = min_max([6, 10, 0, 79])
print(f"min = {low}, max = {high}")

# =====================dict====================
empty_dict = {}
print(empty_dict)
print(type(empty_dict))

person = {
    'name': 'John',
    'age': 35,
    'city': 'New York'
}
print(person)
print(len(person))
print(person['name'])
print(person['city'])
print(person['age'])

person['email'] = 'sfsrgr@gmail.com'
print(person)
#print(person['family'])

print(person.get('family'))
#print(person.get('family', None))
print(person.get('family', 'key not found'))

person['email'] = 'abcrgr@gmail.com'
print(person)

del person['email']
print(person)

print("name" in person)
print("email" in person)

dict_any_types = {
    1: "John",
    "two": 2,
    (0,1): "dfgdrfg"
}

dict_any_types[(True, False)] = True
print(dict_any_types)
dict_any_types[(False, True)] = False
print(dict_any_types)

prices = {"milk": 1.00, "bread": 2.00, "eggs": 3.00}
for product in prices:
    print("product: ", product)

for product, price in prices.items():
    print(f"product: {product}, price: {price}$")

print(list(prices.keys()))
print(list(prices.values()))
print(list(prices.items()))
print(sum(prices.values()))

#================ set =================
colors = {"red", "green", "blue", "yellow", "green"}
print(colors)
print(type(colors))
empty_set = set()
empty_dict = {}
print(type(empty_set))
print(type(empty_dict))

names = ["Sveta", "Masha", "Vita", "Dima", "Sveta"]
print(names)
unique_names = set(names)
print(unique_names)

colors.add("black")
print(colors)

colors.discard("black") # .discard - безопасное удаление
print(colors)
colors.discard("black") # повторное удаление, ничего не происходит
print(colors)
print("black" in colors)
print("red" in colors)

a = {1,2,3,4}
b = {3,4,5,6}
print(a & b) # пересечение {3,4}
print(a | b) # обьединение {1,2,3,4,5,6}
print(a ^ b) # уникальные значения
print(a - b) # разность {1,2}
print(b - a) # разность {5,6}

english_len = {"Anna", "Zanna", "John", "Joey"}
german_len = {"Zanna", "John", "Denis"}
print("Знают 2 языка: ", english_len & german_len)
print("Знают хотя бы 1 язык: ", english_len | german_len)

raw_number = [9,0,7,3,0,5,7,2,8,]
unique_numbers = sorted(set(raw_number))
print(unique_numbers)

#=======================================
"""
Создайте список из 5 любимых блюд.
   а) выведите первое и последнее блюдо;
   б) добавьте ещё одно блюдо в конец;
   в) отсортируйте список по алфавиту и выведите его.
"""
dishes = ["soup", "cake", "plov", "borsch", "bagel"]
print(dishes)
print(f"First food: {dishes[0]}, Last food: {dishes[-1]}") #вывели первое и последнее блюдо
dishes.append("chicken") #добавили ещё одно блюдо в конец
print(dishes)
dishes.sort() #список по алфавиту
print(dishes)
