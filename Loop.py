
for i in range(1,6):
    print(i,end=" ") #use this space if you want to want in same line


##############################################################################
count=0
while count <11:
    print(count)
    count +=1
    sum=(count) #print natural numbers
    
######################################################################################
 #Addtion
n=1 
sum=0
while n<=10:
    sum +=n
    n +=1

print(sum)    

############################################################################################
#Multiplication
num=10
for i in range(1,11):
    print(num * i)

n=8
i=1
while i<=10 :
    mul = n*i
    print(mul)
    i +=1
##############################################################################
mylist =[1,2,3,4,5] # display nos from a list using loop
for i in range(len(mylist)):
 print(mylist[i])


#########################################################
reverselist=[1,2,3,4,5] # print reverse list
reverselist.reverse()
print(reverselist)

v="done" # print done
print(v)

########## display the Fibonacci sequence up to n-th term

nterms = int(input("How many terms? "))

# first two terms
n1, n2 = 0, 1
count = 0

# check if the number of terms is valid
if nterms <= 0:
   print("Please enter a positive integer")
# if there is only one term, return n1
elif nterms == 1:
   print("Fibonacci sequence upto",nterms,":")
   print(n1)
# generate fibonacci sequence
else:
   print("Fibonacci sequence:")
   while count < nterms:
       print(n1)
       nth = n1 + n2
       # update values
       n1 = n2
       n2 = nth
       count += 1

       #########################################
       a=0
       b=1
       for i in range(10):
        print(a,end="")
        a,b=b,a+b