
#list = ()
# tuples are immutable lists
# meaning it can not be modified

names=('hanna','alex',1,23,4.6,True)
print(type(names))

# this a way we change tuple to a list
newlist= list(names)
print(type(newlist))

# * SETS
# * sets are a collection unique unordered unmodified elements
names_set=set()
names_set={'hanna','alex',1,2}
print(names_set)

# * DICTIONARY
# *  in python to hold key value pairs
students={'name':'hanna','age':26,'sec':'B'}
print(len(students)) #outputs the number of keys
print(students['name']) #to access the value for name
students['last_name']='kebede'
print(students)
print('name' in students) #like list to check if name exists in the dicitionary
print(students.pop('last_name'))# removes and returns the removed item.
print(students)

# * WHILE LOOP
count=1
while count<5:
  print(count)
  count+=1
else:
  print('The Loop Is Done!') # we can use else in while loop

# todo even numbers till 10 summation

num=1
num_sum=0
while num<10:
  print(num)
  num_sum=num_sum+num
  num=num+2
print(num_sum)

# # *FORLOOP
# total=0
# for x in range (1,10,2):
#   print(x)
#   total=total+x
# print(total)
# square=1
target=input('input the range')
value=int(target)
for x in range (1,value,1):
  print(x*x)
  
# print(total)
