# Exercise 1 Perform basic tuple operation

a=(1,2,334,"Priyanka",'True')
#  0  1 2     3           4
print (a[3][4]) #nested tuple
b=str(a[2]) #convert int to string for printing int values(only for indexing) # if u wnt to access single digit from multiple(234) digit needs conversion
print(b[2])

# Exercise 2  Tuple Repitation
c= (1,2,3,4,5)
print (c *2)

#Exercise 5 Access Nested Tuples
d= (1,3,4,4567,6,7,8)
e= str(d[3])
print (d[3])

#Exercise 4

f=("priyanka","Anagha","Samata","Dipika")
print (f[::-1]) ## slicling method to reverse as in tuple we cannot use .reverse method

#Exercise 6 Create a Tuple with single item 50

g= (50,)
print (g[0])

#Exercise 7 
h= (1,12,123,1234,12345)
a,b,c,d,e= h
print(a)
print(b)
print (c)
print(d)
e=str(h[4])
print(e[2])

#exercise 8 swap two tuples in python

tuple1= (1,2,3)
tuple2=("a","b","c")
tuple1,tuple2=tuple2,tuple1
print(tuple1,tuple2)

#Exercise 9 copy specific elements from tuple
g= (1,2,3,4,5)
#   0 1 2 3 4
print(g[1: 3]) # i want from 2 to 4 so we need to give one extra
print(g[::-1])#reverse
#print[g[0::3]] # skip 2 values and print (always give the number+1 at the end, here we dont know till what limit we want to skip hence blank)

#nested tuple

t1=(1,2,3,(4,5,6,(7,8,9),10),11)
#               0 1 2
#         0 1 2   3     4
#   0  1 2  3
print(t1[3][3][0])
