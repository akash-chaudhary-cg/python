# Q-1

# num=(4,7,9)
# print(num)

# Q-2

colors = ("red", "blue", "green", "yellow")
print(colors[0])
print(colors[3])

# Q-3

repet = (12, 5, 8, 20, 3)
print(repet.count(5))

# Q-4

fruits = ("apple", "mango", "pear")
print("mango" in fruits)

# Q-5

index = (2, 4, 6, 8, 10, 12)
print(index[1:4])

# Q-6

t1 = (1, 3, 5)
t2 = (2, 4)
print(t1 + t2)

# Q-7

mul = ("ha", "ho")
print(mul * 3)

# Q-8

counted = (5, 2, 5, 7, 5, 9)
print(counted.count(5))

# Q-9

mul_tasks = (14, 3, 9, 6)
print(min(mul_tasks))
print(max(mul_tasks))
print(sum(mul_tasks))

# Q-10

info = ("Mina", 21, "Pune")
name , age , city = info
print(name)
print(age)
print(city)

# Q-11

normal = (3, 6, 9, 12, 15)
reverse = normal[::-1]
print(reverse)

# Q-12

unpack = (10, 20, 30, 40, 50)
first_value , *middle_values , last_values = unpack
print(first_value)
print(middle_values)
print(last_values)

# Q-13

occurrence = (8, 4, 6, 4, 2)
for i in range(0,len(occurrence)):
    if occurrence.count(occurrence[i]) > 1:
        print(i)
        break

# Q-14

origional = (5, 10, 15, 20)
added = (25,)
result = origional + added
print(result)

# Q-15

swap = (7,12)
a , b = swap
a , b = b , a
swap = (a ,b)
print(swap)