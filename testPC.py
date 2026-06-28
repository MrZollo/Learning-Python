"""a = 200
b = 33

if b > a:
    print("b is greater than a")
elif a == b:
    print("a and b are equal")
else:
    print("a is greater than b")"""
    
"""i = 1
while i < 6:
    print(i)
    i += 1
else:
    print("i is no longer less than 6")"""
    
"""fruits = ['banana', 'apple', 'mango']

for index in range(len(fruits)):
    print ('Current fruit :', fruits[index])
    print ("Good bye!")"""
    
"""for x in range(6):
    print(x)
else:
    print("Finally finished!")"""
    
"""i = 2  
while(i<100):
    j=2
    while(j<=(i/j)):
        if not(i%j): break
        j=j+1
    if (j>i/j):
        print(i, " is prime")
    i=i+1
print("Good Bye!")"""

"""fruits = ["apple", "banana", "cherry"]
for x in fruits:
    if x == "banana":
        break
print(x)"""

"""for x in [0, 1, 2]:
    pass"""
   
"""a = int(input("NUM1 :"))
b = int(input("NUM2 :"))
total = a + b 
if 15 <= total <= 20: 
    print(20) 
else: 
    print(total)"""
    
"""x = str(input("Enter Alphabet: "))
vowels = 'aeiouAEIOU' 
if char in vowels: 
    return "Vowel" 
else: 
    return "Consonant"

"""

def run_timing():  
    
    number_of_runs = 0  
    total_time = 0  

    while True:  
        one_run = input("Enter 10 km run time: ")  

        if not one_run:  
            break  

        number_of_runs += 1  
        total_time += float(one_run)  

    average_time = total_time / number_of_runs  

    # Format the average_time to two decimal points  
    print(f"Average of {average_time:.2f}, over {number_of_runs} runs")  

run_timing()