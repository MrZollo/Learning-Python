#try..except blocks

"""try:
    a=5
    b='0'
    print(a/b)
except:
    print("Some error occured.")
print("Out of try except blocks.")"""

#catch specific error type

"""try:  
    a=5  
    b='0'  
    print(a+b)  
except TypeError:  
    print("Unsupported operation.")  
print("Out of try except blocks.") """

#catch mutliple except blocks

"""try:  
    a = 5  
    b = 0  
    print(a / b)  
except TypeError: #TypeError = Raised when a function or operation is applied to an object of incorrect type. 
    print("Unsupported operation.")  
except ZeroDivisionError:  
    print("Division by zero not allowed")  

print("Out of try except blocks.")"""

#try, except, else, finally blocks  

"""try:  
    print('try block')  
    x = int(input('Enter a number: '))  
    y = int(input('Enter another number: '))  
    z = x / y  
except ZeroDivisionError:  
    print("except ZeroDivisionError block")  
    print("Division by 0 not accepted")  
else:  
    print("else block")  
    print("Division = ", z)  
finally:  
    print("finally block")  
    x = 0  
    y = 0  

print("Out of try, except, else and finally blocks.")"""

#raise an exeption

"""try:
    x = int(input("Enter a number up to 100: "))
    if x > 100:
        raise ValueError(x)
except ValueError:
    print(x, "is out of allowed range")
else:
    print(x, "is within the allowed range")"""
    
"""try:  
    n = float(input('Enter a number: '))  
    print(f'n = {n:.2f}')  
except ValueError as e:  
    print("Hey! That's not a valid number!")"""


"""#question 1    
a,b = 56, 0  
try:  
    a / b  
except ZeroDivisionError:  
    print("Hello")  
except SyntaxError:  
    print("Hi")  
except ValueError:  
    print("Okay")  
else:  
    print("Bye")"""
    
#question 2
"""try:  
    fileptr = open("file.txt", "r")  
except (ArithmeticError, IOError) as e:  
    print(e)  
else:  
    print("Successfully Done")  
    fileptr.close()
    """
"""try:
 print('try')
except ValueError:
 print('ValueError')
finally:
 print('finally')"""
 
try:
    if '2' != 2:
        raise ValueError
    else:
        print('same')
except ValueError:
    print('ValueError')
except NameError:
    print('NameError')