'''FUNCTIONS
(1) DEFINE vs CALL
(2) Parameter vs Argument
(3) Keyword & Default Argument
(4) Scope
'''

print("========== DEFINE vs  CALL ============")
# build in function > print() type()
# Function - reusable block of code!
# Instead of block {} in JAVA, Python uses indentation!

#  DEFINE - build


def greet(a):
    print(f"How do you do, {a}")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# CALL - execute
result1 = greet('Adam')
print("result1:", result1)

result2 = greeting('John')
print("result2:", result2)


print("========== DEFINE (parameter) == vs == CALL (argument)========")

#  DEFINE - parameter


def greet(a):
    print(f"How do you do, {a}")


def greeting(b):
    print("greeting is executed")
    return f"Hi {b}"


# CALL - argument
result1 = greet('Adam')
print("result1:", result1)

result2 = greeting('John')
print("result2:", result2)


print("========== Keyword va Default Arguments ========")


#  DEFINE
def give_greet(name, age=25):
    print("give_greet is executed")
    return f"Hi {name}, you are {age} years old!"


# CALL
result1 = give_greet(name="Adam", age=22)
print("result1:", result1)

result2 = give_greet("John")
print("result2:", result2)


print("======= Scope ========")
b = 100  # 3

# DEFINE


def calculate(a, b):  # 2
    c = a * b  # 1   # priority
    print(f"the c value: {c}")


# CALL
calculate(5, 50)
