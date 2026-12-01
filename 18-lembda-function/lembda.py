# Q-1
numbers = lambda a, b: a + b 
print(numbers(20, 30))

# Q-2
square = lambda a: a ** 2
print(square(3))

# Q-3 
cube = lambda a: a ** 3
print(cube(5))

# Q-4
even_odd = lambda a : "Even" if a % 2 == 0 else "odd"
print(even_odd(7))

# Q-5 
greater = lambda a , b : a if  a > b  else b
print(greater(40,39))

# Q-6
temp = lambda c: (c * 9/5) + 32
print(temp(25)) 

# Q-7
count_characters = lambda s: len(s)
string_input = "Hello world"
number_of_characters = count_characters(string_input)
print(number_of_characters)

# Q-8
upscale = lambda u: u.upper()
str = "hellow world"
up = upscale(str)
print(up)

# Q-9
string_input = "Hello World"
last_character = lambda s: s[-1]
last_char = last_character(string_input)
print(last_char)

# Q-10
original_price = 100.0 
discount_percentage = 20 
final_price = lambda price, discount: price * (1 - discount / 100)
price_after_discount = final_price(original_price, discount_percentage)
print(price_after_discount)