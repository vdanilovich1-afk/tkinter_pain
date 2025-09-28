class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age

    def display_info(self):
        print(f'Name: {self.name} Age: {self.age}')


class Work(Person):
    def display_info(self):
        print(f'Work Name: {self.name} Age: {self.age}')

p1 = Person('Вася', 22)
print(p1.name, p1.age)
p1.display_info()

p2 = Person('Петя', 25)
print(p2.name, p2.age)
p2.display_info()


w = Work('Саша', 45)
w.display_info()