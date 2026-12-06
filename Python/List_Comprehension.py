# Simple method print list

# list_1=[]
# for i in range(6):
#     list_1.append(i*i)
# print(list_1)


#List comprehension

# sqr=[i*i for i in range(6)]
# print(sqr)


#List comprehension with condition

# odd_sqr=[i*i for i in range(6) if i%2!=0]
# print(odd_sqr)


list_2=[-2,-4,5,5,-7]
list_2=[0 if 0 > val else val for val in list_2 ]
print(list_2)



word=["python","java","html"]
word=[i.upper() for i in word]
print(word)