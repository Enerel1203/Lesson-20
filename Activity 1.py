empty_list= []
print()

numbers= [1, 2, 3, 4, 5]
print(numbers)

triples= [1, 2, 3, ] * 3
print(triples)

aList= [100, 200, 300, 400, 500]
aList= aList[::-1]
print(aList,"\n")

my_list= [10, 20, 'Jessa', 12,50, 'Emma']
print(my_list[1])
print(my_list[4])

my_list= [10, 20, 'Jessa', 12.50, 'Emma', 25, 50]
print(my_list[2:5])

my_list= [5, 8, 'Tom', 7.50, 'Emma']
for item in my_list:
    print(item)

my_list1= [1, 2, 3]
my_list2= [4, 5, 6]
my_list3= my_list1 + my_list2
print(my_list3)

my_list1.extend(my_list2)
print(my_list1)