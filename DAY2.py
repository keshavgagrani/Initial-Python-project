# VARIABLES

# local variables

def student():
    name = "Keshav"
    print(name)

student()



# Global variables

college = 'ABC College'
def show ():
    print("Welcome to", college)
show()
print('Outsides:', college)

x = 10 
def test():
    x = 99
    print("Inside:", x)
test()
print("Outside:", x)

# Cahngeing global variable inside function

count = 0
def add():
    global count
    count += 1
add()
add()
print(count)

# Global Keyword

score = 0
def add_points(p):
    global score
    score += p
    print("Score:", score)
add_points(10)
add_points(5)
print("Final Score:", score)

# Nested Functions

def outer():
    msg = "Hiii Keshav Gagrani"
    def inner():
        print(msg)
    inner()
outer()

# NonLocal Keyword

def outer():
    count = 0
    def inner():
        nonlocal count
        count += 1
        print("Inner:", count)
    inner()
    inner() 
    print("Outer:", count)
outer()

# LEGB FUNCTION

x = "Global"
def outer():
    x = "Enclosing"
    def inner():
        x = "Local"
        print(x)
    # print(x)
    inner()
    print(x)
outer()
print(x)
print(len("Python"))

# n = 1
# def f():
#     global n
#     n +=1
# print(n)

# y = 5
# def f():
#     global y
#     y += 1
# f()
# print(y)

# def outer():
#     x = 5
#     def inner():
#         nonlocal x


# def f():
#     global a
#     print(a)

# Easy
a = 5

def f():
    
    a = 10
    print(a)
f()
print(a)

# Medium
total = 0 
def add(n):
    global total
    total += n
add(5)
print(total)

# Hard
def outer():
    n = 1
    def inner():
        nonlocal n
        n  = n * 3
    inner()
    inner()
    return n
print(outer())