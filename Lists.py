a=[1,1,12,12.5,"Pri",True]
#   0 1 2 3      4(012)    5
print(a[3])
print(a[4][2])
###############################

#exercise 1 perform basic operations

list=[1,2,3,4,5,6,7,8,9,10]
#     0 1 2 3 4 5
print(list[2]) ######### prnt 3rd element

mylistlen=len(list)
print(mylistlen) ######### list length

##check if list is empty
n=[]
if len(n) ==0:
    print("empty list")
else:
    print("not empty")

######### exercise 2 Perform list manipulation

li=[100,200,300,400,500]
print(li) 
li.append(600) #append element
print(li)
li[1]=800 ##update 
print(li) 
li[2]=700 #insert
print(li[2])
li.remove(600) #remove
print(li)
del li[0] ## remove element at index 0
print(li)




########## exercise 3 - Sum and average of all numbers in a list
n=[10,20,30,40,50]
s= sum(n)
print (s)
l=len(n)
avg=s/l
print(avg)

##########exercise 4- Reverse a list

l=[1,2,3,4,5]
l.reverse()
print(l)

########## exercise 5 : turn every item of the list into its square

listsq=[1,2,3,4,5]
squares=[x**2 for x in listsq]
print(squares)
#### square of specific item in the list
listnum= listsq[2]**2
print(listnum)