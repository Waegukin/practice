''' OBJECTS
(1) What is object
(2) Iterable objects & RANGE
(3) DICTIONARY
(4) Error handling system

'''


import array  # package/module
import math  # package.  / agar biror bir package ni yaxlit Object holatida chaqirmoqchi bo'lsak shu syntax
from math import ceil  # aniq state yoki method larni chaqirmoqchi bo'lsak
print("===== Object bu nima? ======")
# Objectlar o'zini state va methpd property lariga ega bo'lgan data type
# Pythonda hamma narsa Object!

print(type('Hello World!'))
print(type(100))
print(type(True))
print(type(array))
print(type(math))

# Programming Paradigms: Functional programming & OOP(Object Oriented Programming)

# Functional Programming - oddiy konsepsiyalarga tayanadi masalan Variable & Functions lar orqali amalga oshiriladigan chiziqli programming.
# Lekin uning qamrovi va hal qilib berish darajasi OOP dek emas

# OOP(Object Oriented Programming - bu esa juda murakkab va mukammal bo’lgan masalalarni tartibli ravishda hal qilib berish un xizmat qiladigan paradigma

# OOP Big 4 Concept: Abstraction & Encapsulation & Inheritance & Polymorphism
result1 = math.ceil(97.7)  # CALL
print("result1:", result1)

result2 = ceil(98.7)
print("result2:", result2)


print("===== Error handling system ======")
car_dict = dict(name="Toyota", year=2026, electric=True)

try:
    print("passed here")
    result = car_dict["origin"]
    print("result:", result)
except KeyError as err:
    print("No origin satate property found:", err)
else:  # try dagi hammasi to'g'ri bo'lsa ishga tushadi
    print("Executed successfully without errors")
finally:  # bu xato bor yoki yo'q bolsa ha chiqasdi
    print("Final closing logic")
