import copy
a = 10
b = a
b = 20
print(a, b)

c = [1, 2, 3]
d = c  # d reference the same list object as c
d.append(4)
print(f'c: {c}, d: {d}')
e = 10
print(type(c), type(d), type(e))


a1 = 10
b1 = a1
b1 = b1-5
print(a1)
print(b1)

a2 = ["hi", "hello", "hey"]
print("a:", a2)
b2 = a2
print("b:", b2)
b2.append("welcome")
print("a:", a2)
print("b:", b2)

a3 = ["hii", "helloo", "hey"]
print("a:", a3)
b3 = a3.copy()  # shallow copy
print("b:", b3)
b3.append("welcome")
print("a:", a3)
print("b:", b3)

# deep copy
c1 = copy.deepcopy(a3)  # useful for numpy--->arrays
print("c:", c1)
c1.append("greetings")
print('a:', a3)
print("c:", c1)
