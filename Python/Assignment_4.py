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




#Q5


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





















