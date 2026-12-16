age = 18 # int
price = 18.8 # float
name = "Christi" # str
is_name = True # bool

fruits = ["apple", "banana", "cherry"] #list
ages = [12, 34, 34]

#dictionary
person = {
    "name": "Christi",
    "age": 18,
}
#tuple
coordinates = (78.56, 76.89)
#set
unique_numbers = {1,2,6,2,7,1,6} #хранятся уникальные данные, на консоль не выводиться дубликат
print(type(age))
print(type(person))
print(type(coordinates))
print(type(unique_numbers))
print(type(fruits))
print(type(ages))
print(unique_numbers)

#===================================

s1 = 'Victor'
s2 = " I want to say \"hello\" "
print(s1 + s2)
s3 = "First str\nSecond str \nThird str"
print(s3)

first_name = "Christi"
last_name = "Christina"
full_name = first_name + " " + last_name
print(full_name)

long_str = "Mama "*5
print(long_str)

city = "New York"
temperature = 27
text = f"Today is {city}, temperature is {temperature} degrees"
print(text)

word = "Privet"
print(word[0])
print(word[3])
print(word[3:5])
print(word[3:])
print(word[:5])
print(word[1:len(word)])
print(word[1:6])
print(word[1:])
print(word[-1])
print(word[::-1])

text1 = " I like walking "
text2 = " i love walking "
print(text1)
print(text2)
print(text1.lower())
print(text2.upper())
print(text1.title())
print(text2.title())
print(text2.capitalize())

print(text1.strip())
print(text1.lstrip())
print(text1.rstrip())

print(text1.strip().replace('walking', 'hiking'))

parts = text2.split(' ')
print(parts)
print(" ,".join(parts))
print(text2.find('walking'))
print("abracadabra".count('a'))
print("abracadabra".index('a'))
print("4568565".isdigit())
print("4568565b".isdigit())
print("DliulhhiLL#".isalpha())

#=====================================
# 16.12.2026 --> "Year: 2026, month: 12, day: 16"
# v1
text1 = "Year: 2026, month: 12, day: 16"
year1 = 2026
month1 = 12
day1 = 16
text = f"Year: {year1}, month: {month1}, day: {day1}"
print(text)
 # v2
text3 = "16.12.2026"
day, month, year = text3.split(".")
parts = text3.split('.')
print(f"Year: {year}, month: {month}, day: {day}")
print(f"Year: {parts[2]}, month: {parts[1]}, day: {parts[0]}")


