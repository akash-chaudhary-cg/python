#List Assignment
# Q-1
num = [12, 7, 19, 4, 25]
print("First:",num[0])
print("Last:",num[-1])

# Q-2
colors = ["red", "blue", "green", "yellow"]

print(colors[2])


# Q-3
foods = ["bread", "rice", "pasta", "soup", "salad"]

print(foods[-2])


# Q-4
scores = [60, 75, 80, 90]
scores[1] = 85

print(scores)


# Q-5
numbers = [3, 6, 9, 12, 15, 18]

print(numbers[:3])


# Q-6
letters = ["a", "b", "c", "d", "e"]

print(letters[2:])


# Q-7
numbers2 = [2, 4, 6, 8, 10, 12, 14]

print(numbers2[::2])


# Q-8
letters2 = ["p", "y", "t", "h", "o"]

print(letters2[::-1])


# Q-9
numbers3 = [5, 10, 15]
numbers3.append(20)

print(numbers3)


# Q-10
a = [1, 2, 3]
b = [4, 5]

a.extend(b)
print(a)


# Q-11
numbers4 = [4, 2, 4, 7, 4, 9]

print(numbers4.count(4))


# Q-12
numbers5 = [5,8,3,10,1,6]

numbers5.sort()

print(numbers5)


# Q-13
mat = [
    [11, 12, 13],
    [21, 22, 23]
]

print(mat[1][0])


# Q-14
mat2 = [
    [1, 2, 3],
    [4, 5, 6]
]

for j in mat2:
    total = 0
    for k in j:
        total += k
    print(total)


# Q-15
a = [
    [1, 2],
    [3, 4]
]

b = [
    [5, 6],
    [7, 8]
]

result = [
    [0, 0],
    [0, 0]
]

for i in range(len(a)):
    for k in range(len(a[i])):
        result[i][k] = a[i][k] + b[i][k]
        print(result[i][k], end= " ")
    print()