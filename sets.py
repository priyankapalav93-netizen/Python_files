#exercise 1 perform basic set operations

set1 = {1,2,31.5,True}
print (set1)
set2 ={1,2,3,4,False}

#exercise 2 union of sets

a= {1,2,3,4,5}
b={6,7,8,9,10,True}
union_set=a|b
print(union_set)

#exercise 3 intersection of sets
c={2,3,4,5}
d={True,5,3,4,7,9}
intersection_set = c&d
print(intersection_set)

#exercise 4 Difference of set
e= {4,6,7,8}
f={9,10,11,12,4}
diff_set=e-f
print(diff_set)

#erercise 5 symmetric difference ---------- .symmetric_difference()

g={"google",3,7,6,True}
h={"microsoft","google","apple","sun","moon",8,9,4,7,6,False}
sym_diff= g.symmetric_difference(h)
print(sym_diff)

#exercise 6 add a list of elements to a set----- .update()

list1=[1,2,3,4,5,6,7]
set3={8,9,10,1,2,3}
add1= set3.update(list1)
print(set3)

#erwecise 7 set difference update

set4={1,2,3,4,5,6,7}
set5={1,2,3,7,8,True,9}
diff_update= set4.difference_update(set5)
print(set4)

#ex 8  remove items from set simultaneously ---- user -= operator or difference update

set6={1,2,3,4,5,7,8,9}
set7={2,5,7,9,10,11}
set6 -=set7
print(set6)

#ex 9 check subset

x = {"a", "b", "c"}
y = {"f", "e", "d", "c", "b", "a"}
z= x.issubset(y)
print(z)

#ex 10 check superset

x = {"a", "b", "c"}
y = {"f", "e", "d", "c", "b", "a"}
z= x.issuperset(y)
print(z)