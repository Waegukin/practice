''' CLASS 
 (1) Class nima?
 (2) Ordinary va Static properties
 (3) Special, Maxsus method lar
'''

print("===== Class nima? ======")
# CLASS - Object yasovchi shablon=template
# Class - bir-biriga yaqin bo’lgan object larni xosil qilishda bir vositachi,
# Va istalgancha bir-biriga yaqin bo’lgan objectlarni xosil qilishimiz mumkin
# Structure > state & constructor & method


class Person():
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
person2.say_age()


print("===== Static properties ======")
# static state
new_message = Person.message
print("new_message:", new_message)

# static method
Person.explain()
