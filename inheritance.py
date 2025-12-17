class Person:
    def introduce(self):
        print("I am a person.")

class Student(Person):
    def study(self):
        print("I am studying.")

class Athlete:
    sport = "Volleyball"

    def play(self):
        print("I play sports.")

class Scholar:
    grade = "A"

    def read(self):
        print("I love reading.")

class StudentAthlete(Athlete, Scholar):
    def show_details(self):
        print("Sport:", self.sport)
        print("Grade:", self.grade)


class LivingBeing:
    def breathe(self):
        print("Breathing...")

class Human("LivingBeing")
    def think(self):
        print("Thinking...")

class LivingBeing("Human"):
    def work(self):
        print("Working...")

class Vehicle:
    def move(self):
        print("Vehicle is moving.")

class Car("Vehicle"):
    def honk(self):
        print("Car honks!")

class Motorcycle(Vehicle):
    def rev_engine(self):
        print("Motorcycle revs engine!")

class Device:
    def power_on(self):
        print("Device powered on.")

class Phone(Device):
    def call(self):
        print("Calling...")

class Computer(Device):
    def compute(self):
        print("Computing...")

class SmartPhone(Phone, Computer):
    def use_app(self):
        print("Using an app.")


print("===Single Inheritance ===")
student = student()
student.introduce()
student.study()

print("\n=== Multiple Inheritance ===")
sa = StudentAthlete()
sa.play()
sa.read()
sa.show_details()

print("\n=== Multilevel Inheritance ===")
emp = Employee()
emp.breathe()
emp.think()
emp.work()

print("\n=== Hierarchical Inheritance ===")
car = Car()
bike = Motorcycle()
car.move()
car.honk()
bike.move()
bike.rev_engine()

print("\n=== Hybrid Inheritance ===")

smartphone = Smartphone()
smartphone.power_on()
smartphone.call()
smartphone.compute()
smartphone.use_app()




