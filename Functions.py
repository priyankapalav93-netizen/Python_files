def greet(name):
  return print("Hello,"+ name) 
   #print(greet("Priyanka"))
def square(x):
    return print((x * x))
square(4)

    #WAP to create a simple calculator using functions
def addition (n1,n2): 
    return n1+n2
def substraction (n1,n2):
    return n1-n2
def multiplication (n1,n2):
    return n1*n2
def division(n1,n2):
    return n1/n2

print ("select operation")
print (addition(2,2))
print(substraction(2,2))
print(multiplication(2,2))
print (division(2,2))


### using lamda method

add_lambda = lambda x,y : x + y
print(add_lambda(2,3))
sub_lambda = lambda x,y :x-y
print(sub_lambda(4,2))
mul_lambda = lambda x,y : x*y
print(mul_lambda(4,4))
div_lambda = lambda x,y :x/y
print(div_lambda(4,2))

#### Map

numbers=[1,2,3,4]
squared=list(map(lambda x: x**2,numbers))
print (squared)

#Filter

numbers=[1,2,3,4,5]
even_numbers=list(filter(lambda x: x%2 == 0,numbers))
print(even_numbers)


##Reduce
from functools import reduce
numbers=[1,2,3,4]
product=reduce(lambda x,y :x * y,numbers)
print(product)