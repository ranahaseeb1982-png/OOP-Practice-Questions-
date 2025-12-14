# Q1
class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
s1 = Student("Ali", 20)
s2 = Student("Sara", 22)
print(s1.name, s1.age)
print(s2.name, s2.age)

# Q2
class Student:
    def __init__(self, name):
        self.name = name
    def introduce(self):
        print("My name is", self.name)
s = Student("Ahmed")
s.introduce()

# Q3
class Car:
    def __init__(self, model, year):
        self.model = model
        self.year = year
    def start(self):
        print("Car started")
c = Car("Toyota", 2022)
c.start()

# Q4
class Person:
    def __init__(self, name, age):
        self.name = name
        self.age = age
    def show_info(self):
        print(self.name, self.age)
p = Person("Hassan", 25)
p.show_info()

# Q5
class Circle:
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14 * self.radius * self.radius
    def circumference(self):
        return 2 * 3.14 * self.radius
c = Circle(5)
print(c.area(), c.circumference())

# Q6
class Employee:
    def __init__(self, salary):
        self.salary = salary
e = Employee(50000)
e.salary = 60000
print(e.salary)

# Q7
class Book:
    def __init__(self, title):
        self.title = title
    def rename(self, new_title):
        self.title = new_title
b = Book("Old Title")
b.rename("New Title")
print(b.title)

# Q8
class Laptop:
    def __init__(self, brand, price):
        self.brand = brand
        self.price = price
    def discount(self, percent):
        self.price -= self.price * percent / 100
l = Laptop("Dell", 100000)
l.discount(10)
print(l.price)

# Q9
class Rectangle:
    def __init__(self, w, h):
        self.w = w
        self.h = h
    def area(self):
        return self.w * self.h
r = Rectangle(4, 5)
print(r.area())

# Q10
class Calculator:
    def add(self, a, b): return a + b
    def subtract(self, a, b): return a - b
    def multiply(self, a, b): return a * b
    def divide(self, a, b): return a / b
cal = Calculator()
print(cal.add(5, 3))

# Q11
class Counter:
    count = 0
    def __init__(self):
        Counter.count += 1
c1 = Counter()
c2 = Counter()
print(Counter.count)

# Q12
class City:
    def __init__(self, name, population):
        self.name = name
        self.population = population
c = City("Lahore", 11000000)
print(c.name, c.population)

# Q13
class Animal:
    def __init__(self, name):
        self.name = name
    def make_sound(self):
        print("Animal sound")
a = Animal("Dog")
a.make_sound()

# Q14
class Student:
    def __init__(self, marks):
        self.marks = marks
    def get_grade(self):
        return "Pass" if self.marks >= 50 else "Fail"
s = Student(65)
print(s.get_grade())

# Q15
class Fan:
    def __init__(self, speed):
        self.speed = speed
    def change_speed(self, new_speed):
        self.speed = new_speed
f = Fan(1)
f.change_speed(3)
print(f.speed)

# Q16
class BankUser:
    def __init__(self, balance):
        self.balance = balance
    def deposit(self, amount):
        self.balance += amount
    def withdraw(self, amount):
        self.balance -= amount
b = BankUser(1000)
b.deposit(500)
print(b.balance)

# Q17
class Movie:
    def __init__(self, rating):
        self.rating = rating
    def update_rating(self, new_rating):
        self.rating = new_rating
m = Movie(4)
m.update_rating(5)
print(m.rating)

# Q18
class Phone:
    def __init__(self, battery):
        self.battery = battery
    def check_battery(self):
        print(self.battery, "%")
p = Phone(80)
p.check_battery()

# Q19
class Temperature:
    def __init__(self, c):
        self.c = c
    def to_fahrenheit(self):
        return (self.c * 9/5) + 32
t = Temperature(25)
print(t.to_fahrenheit())

# Q20
class ShopItem:
    def __init__(self, price, qty):
        self.price = price
        self.qty = qty
    def total_price(self):
        return self.price * self.qty
item = ShopItem(100, 3)
print(item.total_price())

# Q21
class Animal:
    def move(self):
        print("Animal moves")
class Dog(Animal):
    def bark(self):
        print("Dog barks")

# Q22
class Vehicle:
    pass
class Car(Vehicle):
    def __init__(self, seats):
        self.seats = seats

# Q23
class Parent:
    def __init__(self, name):
        self.name = name
class Child(Parent):
    def __init__(self, name):
        super().__init__(name)

# Q24
class Parent:
    def start(self):
        print("Parent start")
class Child(Parent):
    def start(self):
        print("Child start")

# Q25
class Shape:
    pass
class Circle(Shape):
    def area(self, r):
        return 3.14 * r * r
class Square(Shape):
    def area(self, s):
        return s * s

# Q26
class LivingThing:
    pass
class Animal(LivingThing):
    pass
class Dog(Animal):
    pass

# Q27
class Student:
    pass
class Athlete:
    pass
class ScholarAthlete(Student, Athlete):
    pass

# Q28
class Furniture:
    pass
class Table(Furniture):
    def __init__(self, legs):
        self.legs = legs
class Chair(Furniture):
    def __init__(self, material):
        self.material = material

# Q29
class Parent:
    def info(self):
        print("Parent")
class Child(Parent):
    def info(self):
        print("Child")

# Q30
class BankAccount:
    pass
class SavingsAccount(BankAccount):
    def __init__(self, interest):
        self.interest = interest

# Q31
class Transport:
    pass
class Bus(Transport):
    pass
class Train(Transport):
    pass
class Flight(Transport):
    pass

# Q32
class Parent:
    def show(self):
        print("Parent")
class Child(Parent):
    def show(self):
        super().show()

# Q33
class Device:
    pass
class Laptop(Device):
    pass
class Mobile(Device):
    pass
class Tablet(Device):
    pass

# Q34
class Animal:
    pass
class Dog(Animal):
    pass
class Cat(Animal):
    pass
class Cow(Animal):
    pass

# Q35
class A:
    pass
class B:
    pass
class C(A, B):
    pass

# Q36
class Cat:
    def sound(self):
        print("Meow")
class Dog:
    def sound(self):
        print("Bark")
for a in [Cat(), Dog()]:
    a.sound()

# Q37
class Teacher:
    def work(self):
        print("Teaching")
class Doctor:
    def work(self):
        print("Treating")
def do_work(obj):
    obj.work()
do_work(Teacher())
do_work(Doctor())

# Q38
class Shape:
    def calculate(self):
        pass
class Square(Shape):
    def calculate(self):
        print("Square area")
class Circle(Shape):
    def calculate(self):
        print("Circle area")
class Triangle(Shape):
    def calculate(self):
        print("Triangle area")

# Q39
class Human:
    def greet(self):
        print("Hello")
class Robot:
    def greet(self):
        print("Beep")
for x in [Human(), Robot()]:
    x.greet()

# Q40
class Bird:
    def fly(self):
        print("Bird flies")
class Crow(Bird):
    def fly(self):
        print("Crow flies")
class Penguin(Bird):
    def fly(self):
        print("Penguin cannot fly")

# Q41
print(len([1,2,3]))
print(len({"a":1}))
print(len((1,2)))

# Q42
class Staff:
    def duty(self):
        print("Staff duty")
class Chef(Staff):
    def duty(self):
        print("Cooking")
class Waiter(Staff):
    def duty(self):
        print("Serving")

# Q43
class Vehicle:
    def move(self):
        print("Vehicle moves")
def move_vehicle(v):
    v.move()

# Q44
class Music:
    def play(self):
        print("Music playing")
class Game:
    def play(self):
        print("Game playing")

# Q45
class Payment:
    def pay(self):
        pass
class CardPayment(Payment):
    def pay(self):
        print("Paid by card")
class OnlinePayment(Payment):
    def pay(self):
        print("Paid online")

# Q46
class BankAccount:
    def __init__(self):
        self.__balance = 0
    def deposit(self, a):
        self.__balance += a
    def show_balance(self):
        print(self.__balance)

# Q47
class Laptop:
    def __init__(self, price):
        self._price = price

    def show_price(self):
        print(self._price)

# Q48
class Student:
    def __init__(self):
        self.__marks = 0
    def set_marks(self, m):
        if m >= 0:
            self.__marks = m

# Q49
class Employee:
    def __init__(self, salary):
        self.__salary = salary

    def get_bonus(self):
        return self.__salary * 0.1

# Q50
class Car:
    def __init__(self, engine):
        self.__engine_number = engine
    def get_engine(self):
        return self.__engine_number

# Q51
class Book:
    def __init__(self):
        self.__available=True

# Q52
class Patient:
    def calculate_priority(self): return 1
class EmergencyPatient(Patient):
    def calculate_priority(self): return 10

# Q53
class Product:
    def price(self): return 100

# Q54
class Device:
    def on(self): print("On")
    def off(self): print("Off")

# Q55
class BankAccount:
    def __init__(self,b):
        self.__b=b

# Q56
class Person:
    def get_role_info(self): print("Person")

# Q57
class Vehicle:
    def calculate_rent(self,days): return days*100

# Q58
class Character:
    def attack(self): print("Attack")

# Q59
class Order:
    def get_total_price(self): return 500

# Q60
class Researcher:
    def calculate_contribution(self): return 1
class SeniorResearcher(Researcher):
    def calculate_contribution(self): return 5