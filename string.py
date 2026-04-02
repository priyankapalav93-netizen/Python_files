a="Rishi"
#   01234
print(a[2])
print(a[1:5]) # slicing index+1
b=35678900
#b="35678900"

#Display numbers from a string using loop

for i in str(b):     #str is inbuild method used to convert int into a string -converts the specified value into a string.
    print(i)


    ##string formatting

name="Priyanka"
age= 33
print(f"My name is {name} and I am {age}years old") #### f is used at the start of the "" for formatting the string

    ## string concatenation
print(name , age) ######## , is used for concatenation
print (name + str(age)) ##### without , it will not take space
print (name ,+ age)