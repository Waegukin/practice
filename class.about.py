''' CLASS 
 (1) Class nima?
 (2) Ordinary va Static properties
 (3) Special, Maxsus (magic) method lar
'''

print("===== Class nima? ======")
# CLASS - Object yasovchi shablon=template
# Class - bir-biriga yaqin bo’lgan object larni xosil qilishda bir vositachi,
# Va istalgancha bir-biriga yaqin bo’lgan objectlarni xosil qilishimiz mumkin
# Structure > state & constructor & method


class Person():  # Person classi orqali
    # state
    message = "class state property"

    # constructor
    def __init__(self, name, age):
        self.name = name
        self.age = age

    # method
    def introduce(self):
        print(f"{self.name} says: How do you do!")

    def say_age(self):
        print(f"{self.name} says I am {self.age}!")

    @classmethod
    def explain(cls):
        print("static method property executed")


person1 = Person("Justin", 25)
person2 = Person("Martin", 35)
person3 = Person("John", 22)

# ordinary state (oddiy)
print("person1.name:", person1.name)
# ^
# ordinary state va methodlar doim objectlar bilan yuradi
# \/
# ordinary method
person1.introduce()
person3.say_age()


print("===== Static properties ======")
# static state
new_message = Person.message
print("new_message:", new_message)

# static method
Person.explain()


print("===== Special, Maxsus (magic) method lar ======")
# Python ning eng ko'p ishlatiladigan special/maxsus method lari:
# __init__ __new__ __str__ __call__ __getitem__ __eq__ __len__ ...add()


class Car():
    # state
    description = "This class makes cars"

    # constructor
    def __new__(cls, *args):
        print("*__new__*")
        return super().__new__(cls)

    def __init__(self, name, year):
        self.name = name
        self.year = year

    # method

    def start_engine(self):
        print(f"the {self.name} started engine!")

    def stop_engine(self):
        print(f"the {self.name} stopped engine!")

    def __str__(self):
        return f"{self.name} was produced in {self.year} year!"

    def __call__(self):
        print("Object called as function!")
        return True


my_car = Car("Ferrari", 2025)
my_car.start_engine()
my_car.stop_engine()

print("------")
your_car = Car("Toyota", 2026)
print(your_car)
your_car()  # CALL
