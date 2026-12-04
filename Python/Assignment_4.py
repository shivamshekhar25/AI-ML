# #Q1 topic class and object

# class BankAccount:
#     def __init__(self,account_number,owner_number,balance):
#         self.account_number=account_number
#         self.owner_number=owner_number
#         self.balance=balance

#     def deposit(self,amount):
#         self.balance+=amount
#         print("amount deposit",amount)

#     def withraw(self,amount):
#         if amount<=self.balance:
#             self.balance-=amount
#             print("withdrwal amount",amount)
#         else:
#             print("unsufficient balance")
#     def check_balance(self):
#         print("current balance",self.balance)



# account1=BankAccount(204,"shivam",500000)

# account1.deposit(5000)
# account1.withraw(50000)
# account1.check_balance()

#Q2 topic classes and object




# class Book:
#     def __init__(self, title, author):
#         self.title = title
#         self.author = author
#         self.reviews = []

#     def add_review(self, review):
#         self.reviews.append(review)

#     def count_reviews(self):
#         return len(self.reviews)

#     def display_reviews(self):
#         for review in self.reviews:
#             print(review)


# # Creating an object
# b1 = Book("Python Basics", "Rahul")

# # Adding reviews
# b1.add_review("Very useful book")
# b1.add_review("Easy to understand")
# b1.add_review("Good for beginners")

# # Displaying details
# print("Title:", b1.title)
# print("Author:", b1.author)
# print("Total Reviews:", b1.count_reviews())

# print("All Reviews:")
# b1.display_reviews()


# #Q3  topic=> Encapsulation

# class Student:
#     def __init__(self,name,roll_no,marks):
        


# #name validation
#         if name=="":
#             raise ValueError("Name cannot be empty")
#         else:
#             self._name=name

# # roll num validation

#         if roll_no<1 or roll_no>100:
#             raise ValueError("rol nu between 1 to 100")
#         else:
#             self._roll_no=roll_no
# # Marks Validation

#         if marks<0:
#             raise ValueError("marks not negatiave")
#         else:
#             self._marks=marks

# #method

#     def display(self):
#         print("Name:",self._name)
#         print("Rol_no:" ,self._roll_no)
#         print("marks:",self._marks)

# # object
# s1=Student("Shivam",101,-55)
# #calling
# s1.display()

#------------------------------------------------------------


#getter and setter


class Student:
    def __init__(self, name, roll_no, marks):
        if name == "":
            raise ValueError("Name cannot be empty")
        self._name = name

        if roll_no < 1 or roll_no > 100:
            raise ValueError("Roll number must be between 1 and 100")
        self._roll_no = roll_no

        if marks < 0:
            raise ValueError("Marks cannot be negative")
        self._marks = marks

    # Getter Methods
    def get_name(self):
        return self._name

    def get_roll_no(self):
        return self._roll_no

    def get_marks(self):
        return self._marks

    # Setter Methods
    def set_name(self, name):
        if name == "":
            raise ValueError("Name cannot be empty")
        self._name = name

    def set_roll_no(self, roll_no):
        if roll_no < 1 or roll_no > 100:
            raise ValueError("Roll number must be between 1 and 100")
        self._roll_no = roll_no

    def set_marks(self, marks):
        if marks < 0:
            raise ValueError("Marks cannot be negative")
        self._marks = marks


# Object
s1 = Student("Shivam", 25, 85)

# Getter
print(s1.get_name())
print(s1.get_roll_no())
print(s1.get_marks())

# Setter
s1.set_name("Rahul")
s1.set_roll_no(50)
s1.set_marks(90)

# Updated Data
print("Updated Name:", s1.get_name())
print("Updated Roll No:", s1.get_roll_no())
print("Updated Marks:", s1.get_marks())


#Q5 topic Function Over Riding


class Shape:
    def area(self):
        pass


class Circle(Shape):
    def area(self):
        r = 5
        print("Circle Area:", 3.14 * r * r)


class Rectangle(Shape):
    def area(self):
        length = 10
        width = 5
        print("Rectangle Area:", length * width)


class Triangle(Shape):
    def area(self):
        base = 10
        height = 5
        print("Triangle Area:", 0.5 * base * height)


# Creating Objects

c = Circle()
r = Rectangle()
t = Triangle()


# Calling Methods

c.area()
r.area()
t.area()




#Q5 topic inheritance


class Vehicle:

    def __init__(self, brand, model):
        self.brand = brand
        self.model = model


class Car(Vehicle):

    def __init__(self, brand, model, seats):
        super().__init__(brand, model)
        self.seats = seats


class Bike(Vehicle):

    def __init__(self, brand, model, engine_cc):
        super().__init__(brand, model)
        self.engine_cc = engine_cc


car1 = Car("Toyota", "Fortuner", 7)
bike1 = Bike("Royal Enfield", "Classic 350", 350)

print("Car Details:")
print(car1.brand)
print(car1.model)
print(car1.seats)

print("\nBike Details:")
print(bike1.brand)
print(bike1.model)
print(bike1.engine_cc)


#Q6  Abstraction


# Import ABC and abstractmethod
from abc import ABC, abstractmethod


# Parent Abstract Class
class Employee(ABC):

    # Abstract Method
    @abstractmethod
    def calculate_salary(self):
        pass


# Child Class 1
class Intern(Employee):

    def __init__(self, stipend):
        self.stipend = stipend

    # Implementing Abstract Method
    def calculate_salary(self):
        return self.stipend


# Child Class 2
class FullTimeEmployee(Employee):

    def __init__(self, monthly_salary):
        self.monthly_salary = monthly_salary

    # Implementing Abstract Method
    def calculate_salary(self):
        return self.monthly_salary


# Child Class 3
class ContractEmployee(Employee):

    def __init__(self, hourly_rate, hours):
        self.hourly_rate = hourly_rate
        self.hours = hours

    # Implementing Abstract Method
    def calculate_salary(self):
        return self.hourly_rate * self.hours


# Creating Objects

intern1 = Intern(10000)

employee1 = FullTimeEmployee(50000)

contract1 = ContractEmployee(500, 80)


# Displaying Salary

print("Intern Salary:", intern1.calculate_salary())

print("Full Time Employee Salary:", employee1.calculate_salary())

print("Contract Employee Salary:", contract1.calculate_salary())



#Q7 Concept: Constructor Overloading (with Default Parameters) 


# Creating Person Class
class Person:

    # Constructor with Default Parameters
    def __init__(self, name, age=None, address=None):

        # Assigning values to instance variables
        self.name = name
        self.age = age
        self.address = address

    # Method to display person details
    def display(self):

        print("Name:", self.name)
        print("Age:", self.age)
        print("Address:", self.address)


# Creating Object 1 (Only Name)
p1 = Person("Aman")

# Creating Object 2 (Name and Age)
p2 = Person("Rahul", 21)

# Creating Object 3 (Name, Age and Address)
p3 = Person("Shivam", 22, "Delhi")


# Displaying Details
print("Person 1 Details:")
p1.display()

print("\nPerson 2 Details:")
p2.display()

print("\nPerson 3 Details:")
p3.display()





#Q8 Concept:Instance & Class Attributes 


# Creating Player Class
class Player:

    # Class Attribute
    player_count = 0

    # Constructor
    def __init__(self, name, level):

        # Instance Attributes
        self.name = name
        self.level = level

        # Increasing Player Count
        Player.player_count += 1

    # Method to Display Player Details
    def display(self):

        print("Player Name:", self.name)
        print("Player Level:", self.level)


# Creating Objects
p1 = Player("Aman", 5)
p2 = Player("Rahul", 10)
p3 = Player("Shivam", 15)


# Displaying Player Details
print("Player 1 Details:")
p1.display()

print("\nPlayer 2 Details:")
p2.display()

print("\nPlayer 3 Details:")
p3.display()


# Displaying Total Players
print("\nTotal Players:", Player.player_count)


#Q9  Concept: Multiple Inheritance 

# Parent Class 1
class Herbivore:

    def __init__(self, plant_food):
        self.plant_food = plant_food

    # Method to eat plants
    def eat_plants(self):
        print("Eats:", self.plant_food)


# Parent Class 2
class Carnivore:

    def __init__(self, meat_food):
        self.meat_food = meat_food

    # Method to eat meat
    def eat_meat(self):
        print("Eats:", self.meat_food)


# Parent Class 3
class Omnivore:

    def __init__(self, food_type):
        self.food_type = food_type

    # Method to eat both types of food
    def eat_both(self):
        print("Food Type:", self.food_type)


# Child Class inheriting all three classes
class Bear(Herbivore, Carnivore, Omnivore):

    def __init__(self, plant_food, meat_food, food_type):

        # Calling Parent Class Constructors
        Herbivore.__init__(self, plant_food)
        Carnivore.__init__(self, meat_food)
        Omnivore.__init__(self, food_type)

    # Bear Information
    def display(self):
        print("Bear Information")


# Creating Object
b1 = Bear("Plants", "Meat", "Plants and Meat")


# Calling Methods
b1.display()
b1.eat_plants()
b1.eat_meat()
b1.eat_both()


#Q10 Mini project oops concept_________________

# User Class
class User:

    def __init__(self, name):
        # Store User Name
        self.name = name


# Message Class
class Message:

    def __init__(self, sender, content):
        # Store Sender and Message
        self.sender = sender
        self.content = content

    # Display Message
    def display(self):
        print(self.sender, ":", self.content)


# ChatRoom Class
class ChatRoom:

    def __init__(self, room_name):

        # Store Chatroom Name
        self.room_name = room_name

        # Empty List for Users
        self.users = []

        # Empty List for Messages
        self.messages = []

    # User Join Method
    def join(self, user):

        self.users.append(user)

        print(user.name, "joined the chatroom")

    # User Leave Method
    def leave(self, user):

        if user in self.users:

            self.users.remove(user)

            print(user.name, "left the chatroom")

        else:
            print("User is not in the chatroom")

    # Send Message Method
    def send_message(self, user, content):

        if user in self.users:

            msg = Message(user.name, content)

            self.messages.append(msg)

            print("Message Sent Successfully!")

        else:
            print("Please join the chatroom first!")

    # Show Chat History Method
    def show_history(self):

        print("\nChat History:")

        for msg in self.messages:

            msg.display()


# Creating Users
user1 = User("Aman")
user2 = User("Rahul")


# Creating ChatRoom Object
room = ChatRoom("Python Group")


# Users Joining ChatRoom
room.join(user1)
room.join(user2)


# Sending Messages
room.send_message(user1, "Hello Everyone!")

room.send_message(user2, "Hello Aman!")


# Showing Chat History
room.show_history()


# User Leaving ChatRoom
room.leave(user2)















