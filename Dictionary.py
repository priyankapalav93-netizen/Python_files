a={"k1":"Priyanka","k2":33}   #Exercise 1- Perform basic dictionary operations
# key : value 
print (a["k1"])

# Exercise 3 Dictionary from List
list1=["Priyanka", "Anagha","Samata", "Dipika"]
list2 =[25,26,27,28]
a ={i : j for i,j in zip(list1,list2)}
print (a)

#Exercise 4 clear dictionary

dictionary={"k1":"Priyanka", "k2":"Anagha","k3":"Samata"}
dictionary.clear()  #use clear method
print (dictionary)

#Merge 2 python dictionaries
D1={"k1":21,"k2":22,"k3":23,"k4":24}
D2={"M1":1,"M2":2,"M3":3,"M4":4}
#merge= D1|D2  #use pipe
merge1 ={**D1,**D2}
print(merge1)

#Exercise 6 count character frequencies
string1="Priyanka"     #Since indexing only work for empty dictory, it will use key and for empy dictory it will take the index
fre={}
for i in string1:
    if i in fre:
        fre[i]+=1
    else:
        fre[i]=1
print(fre)

#exercise 7 nested dictionary

student= {
    "subject": {
        "physics":{
            "marks": 50
        }
    }
}
print(student["subject"]["physics"]["marks"])

#Exercise 9 Modify nested dictonary

stu_dic={"student":
            {"name":"abc",
            "marks":
            {
                "maths":100,
                "English" : 60,
                "Marathi":90
             }
            }
        }
print(stu_dic["student"]["marks"]["Marathi"])





#from keys mehod ---------Exercise 10 
employees= ['kelly','Emma']
defaults={"designation":'Developer',"salary":8000}
dc=dict.fromkeys(employees,defaults)
print(dc)