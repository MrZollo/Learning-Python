"""class car:
    year = 2016
    mpg = 20
    speed = 100
    
    def __init__(car1):  
        car1.year    
        car1.mpg   
        car1.speed 

    def accelerate(car1):  
        return car1.speed + 20   

    def brake(car1):  
        return car1.speed - 50 
        
car1 = car()  
print("Year:", car1.year)           
print("Miles per Gallon:", car1.mpg)
print("Current Speed:", car1.speed)     
print("Speed after accelerating:", car1.accelerate())
print("Speed after braking:", car1.brake())
"""
"""class Employee:
    empCount = 0
    
    def __init__(self, name, salary):  
        self.name = name  
        self.salary = salary  
        Employee.empCount += 1  
        
    def displayCount(self):  
        print("Total Employee %d" % Employee.empCount)
              
    def displayEmployee(self):  
        print("Name : ", self.name, ", Salary: ", self.salary)
        
emp1 = Employee("Zara", 2000)
emp2 = Employee("Manni", 5000)  
emp1.displayEmployee()  
emp2.displayEmployee()  
print("Total Employee %d" % Employee.empCount) #%d is numbering output within string"""
"""
class Point:  
    def __init__(self, x=0, y=0):  
        self.x = x  
        self.y = y  
    
    def __del__(self):
        class_name = self.__class__.__name__  
        print(class_name, "destroyed")  

pt1 = Point()  
pt2 = pt1  
pt3 = pt1  
print(id(pt1), id(pt2), id(pt3))  
del pt1
del pt2
del pt3"""

"""class A:  
    a = "I am a class attribute!"  

x = A()  
y = A() 
 
print(x.a)  
print(y.a) 
print(A.a)"""  
"""
class Person:
    def __init__ (self):
        self.name = "john"
        self.age = 30

print("\nOutput:")
person = Person()
print(person.name)
print(person.age)

class Person:
    def __init__ (self, name, age):
        self.name = name
        self.age = age

print("\nOutput:")
person = Person("Alice", 25)
print(person.name)
print(person.age)

class MyClass:
    def __init__ (self):
        self.arg1 = 10
        self.arg2 = 20

print("\nOutput:")
obj = MyClass()
print(obj.arg1)
print(obj.arg2)"""
"""
from datetime import date

class Student:
    def __init__(self, name, age):
        self.name = name
        self.age = age
        
    @classmethod
    def calculate_age(cls, name, birth_year):
        return cls(name, date.today().year - birth_year)
    
    def show(self):
        print(self.name + "'s age is: " + str(self.age))

jessa = Student('Jessa', 20)
jessa.show()

joy = Student.calculate_age("Joy", 1995)
joy.show()

class School:
    name = 'ABC School'
    
    def school_name(cls):
        print('School name is : ', cls.name)

School.school_name = classmethod(School.school_name)
School.school_name()"""

# List Operations
# Create a list of favorite movies, add a new movie, and print the updated list
favorite_movies = ["Inception", "The Matrix", "Interstellar"]
favorite_movies.append("Parasite")  # Add a new movie
print("Updated list of favorite movies:", favorite_movies)

print("\n")

# Tuple Operations
# Create a tuple of favorite books and print each book on a new line
favorite_books = ("1984", "To Kill a Mockingbird", "Pride and Prejudice")
print("Favorite books:")
for book in favorite_books:
  print(book)
  
print("\n")
  
# Dictionary Operations
# Create a dictionary with information about your favorite movie and print each key-value pair
favorite_movie_info = {
  "title": "Inception",
  "director": "Christopher Nolan",
  "year": 2010
}
print("Favorite movie information:")
for key, value in favorite_movie_info.items():
  print(f"{key}: {value}")
  
print("\n")

# Set Operations
# Create a set of favorite sports, add a new sport, and print the updated set
favorite_sports = {"Basketball", "Soccer", "Tennis"}
favorite_sports.add("Badminton")  # Add a new sport
print("Updated set of favorite sports:", favorite_sports)