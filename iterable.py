print("===== Iterable objects & RANGE =====")
# Iterable object lar (ITERATE)takrorlanish, xususiyatiga ega bo'lgan objectlar
# dict tuple list range map filter string-bu eng sodda iterable object

range_obj = range(3)  # [0, 3]
print("range_obj:", range_obj)

for letter in "MIT":
    print(f"the letter: {letter}")
for ele in range_obj:
    print(f"the element: {ele}")


print("===== DICTIONARY =====")
# DICTIONARY bu JSON Object! Pythonda DICTIONARY larni JSON formatda xosil qilinadi

person = {"name": "Justin", "age": 25, "single": True}
# to'g'ridan to'g'ri kiritish
person_obj = dict(name="Justin", age=25, single=True)
# key va value larni kiritib (Keyword argument larini)
print(f"the person: {person}")
print(f"the person_obj: {person_obj}")

# method: get() # dictionary bn built teng xolatda keladi
# name = person_obj ["name"]
name = person_obj.get("name")
hobby = person_obj.get("hobby")
balance = person_obj.get("balance", 0)
print(f"the name: {name}, hobby: {hobby} and balance: {balance}")


for key in person_obj:  # person Objectini iterate qilamiz
    print(f"the key: {key}")
