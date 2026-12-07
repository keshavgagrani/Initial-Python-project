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