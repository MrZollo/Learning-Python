"""fruits = ['apple', 'banana', 'cherry'] #append()
fruits.append("orange")
print(fruits)

fruits = ['apple', 'banana', 'cherry', 'orange'] #clear()
fruits.clear()
print(fruits)

fruits = ['apple', 'banana', 'cherry', 'orange'] #copy()
x = fruits.copy()
print(x)

fruits = ['apple', 'banana', 'cherry', 'cherry', 'cherry'] #count()
x = fruits.count("cherry")
print(x)

fruits = ['apple', 'banana', 'cherry'] #extend()
cars = ['Ford', 'BMW', 'Volvo']
fruits.extend(cars)
print(fruits)

fruits = ['apple', 'banana', 'cherry'] #index()
x = fruits.index("cherry")
print(x)

fruits = ['apple', 'banana', 'cherry'] #insert()
fruits.insert(1, "orange")
print(fruits)

fruits = ['apple', 'banana', 'cherry'] #pop()
fruits.pop(1)
print(fruits)

fruits = ['apple', 'banana', 'cherry'] #remove() 
fruits.remove("banana")
print(fruits)
 
fruits = ['apple', 'banana', 'cherry'] #reverse()
fruits.reverse()
print(fruits)
 
cars = ['Ford', 'BMW', 'Volvo'] #sort()
cars.sort()
print(cars)
"""
"""
List = []  
print("Initial blank List: ")  
print(List)  
 
List.append(1)  
List.append(2)  
List.append(4)  
print("\nList after Addition of Three elements: ")  
print(List)  
 
for i in range(1, 4):  
    List.append(i)  
    print("\nList after Addition of elements from 1-3: ")  
    print(List)  
 
List.append((5, 6))  
print("\nList after Addition of a Tuple: ")  
print(List)  
 
List2 = ['For', 'Geeks']  
List.append(List2)  
print("\nList after Addition of a List: ")  
print(List)  """

"""my_tuple = ()  
print(my_tuple)  

my_tuple = (1, 2, 3)  
print(my_tuple)  

my_tuple = (1, "Hello", 3.4)  
print(my_tuple)  

my_tuple = ("mouse", [8, 4, 6], (1, 2, 3))  
print(my_tuple)  

my_tuple = (1, 3, 7, 8, 7, 5, 4, 6, 8, 5)
x = my_tuple.count(7)
print(x)

my_tuple = ("Saya", "Saya", "Awak")
x = my_tuple.count("Saya")
print(x)"""

"""sampleDictionary = {"name": "admin", "password": "pas123"}  
print(sampleDictionary ["name"]) 
print(sampleDictionary ["password"])  
print(sampleDictionary) """ 

"""Ccapital = {"Germany": "Berlin", "Canada": "Ottawa", 
            "England": "London", "Johor": "Johor Bahru",
            "Kelantan": "Kota Baru", "Japan": "Tokyo",} 

for key, value in Ccapital.items():
    print(f"{key} : {value}")"""
    
"""letters = 'abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ'
string_letters = str(letters)
lists_letters = list(letters)
tuples_letters = tuple(letters)
sets_letters = set(letters)

print("\nString: ", string_letters)
print("\nLists: ", lists_letters)
print("\nTuples: ", tuples_letters)
print("\nSets: ", sets_letters)"""

"""x=str(input("Enter tuple element: "))
tuplex = tuple(x)

for index in range(len(tuplex)):
    print(f"tuple[{index}] = {tuplex[index]}")"""
    
"""book = {"Title": "Python", "Author": "Fatimah", 
            "Publisher": "PMJ"} 

print("The Book List: ")
for key, value in book.items():
    print(f"({key} , {value})")"""


print("Printing employee data...")

employee = ["Cho Sang Woo", 218, "South Korea"]
print(f"Name : {employee[0]}, ID: {employee[1]}, Country: {employee[2]}\n")

print("Printing departments...")

departments = [["Computer Sains", 10],["Social Science", 11]]
for i, dept in enumerate(departments):
    print(f"Department {i + 1}:")
    print(f"Name: {dept[0]}, ID: {dept[1]}")
    
print("\nHead Of Department Details ....")
hod_list = [["Mr. Oh Il Nam", 10],["Mr. Seong Ki Hoon", 11]]

print(f"CS HOD Name: {hod_list[0][0]}, Id: {hod_list[0][1]}")
print(f"IT HOD Name: {hod_list[1][0]}, Id: {hod_list[1][1]}")

print("\nPrint Class List")
print(type([]), type([]), type([]), type([]), type([]))