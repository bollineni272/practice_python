# print("Hello World")



# Operators:

# # Arithmetic Operator:
# x = 10
# y = 2
# print(x+y)
# print(x-y)
# print(x*y)
# print(x/y)
# print(x%y)
# print(x**y)
# print(x//y)


# # Assignment Operator:
# x = 5
# x += 4
# x -= 4
# x *= 4
# x /= 4
# x %= 4
# x **= 4
# x //= 4
# print(x)



# #Comparision operator:
# x = 10
# y = 5

# if x == y:
#     print("x is equal to y")

# if x != y:
#     print("x is not equal to y")
    
# if x < y:
#     print("x is less than y")

# if x > y:
#     print("x is greater than y")

# if x <= y:
#     print("x is less than or equal to y")

# if x >= y:
#     print("x is greater than or equal to y")
    
# if 1 < x < 20:
#     print("x is in between of 1 to 20")


# # Logical Operator:
# name = input("Enter your name:")
# age = int(input("Enter age:"))
# if age >= 18 and name == "swathi":
#     print(f"{name} is eligible for elections")
# else: 
#     print(f"{name} is not eligible for elections")




# number = [10, 2, 5, 20, 7]
# # find second largest number
# data = list(set(number))
# data_1 = data.sort()
# print(data[-2])
# # find max number
# print(max(number))



#list
# number = list(range(1,5))
# numbers = list(range(5))
# print(number,numbers)
# data = [1,2,3,["apple","banana"],4]
# fruits = data[3]
# print(fruits[0],"is a fruit")
# print(f"{fruits[0]} is a fruit.")
# print("{} is a fruit".format(fruits[0]))


# fruits =["apple","cherry","banana"]
# newlist = [x for x in fruits if "a"in x]
# # newlist = [x if x!= "apple" else "cherry" for x in fruits]
# print(newlist)



# #types of list:
# #Normal list:
# numbers = [1,2,3,5,4]

# #mixed list:
# data = ["a","b","f",3.5,4]

# # # nested list:
# list_data = ["apple", "banana",[1,2,4,3],"cherry"]
# numbers.append(7)
# numbers.insert(1,3)
# numbers.extend(list_data[2])
# numbers.pop(2)
# numbers.clear()
# data.remove("a")
# numbers.sort()
# numbers.reverse()
# new = numbers.copy()
# print(new, "nnnnnnnnnnnn")
# print(data)
# print(numbers)



# #while loop
# i = 1
# while i <= 6:
#     print(i)
#     if i == 3:
#         break
#     i += 1

# #count of a string:
# data = "python"
# i = 0
# for d in data:
#     i += 1
# print(i)

# #Add a item in tuple
# tuple_data = ("Apple", "banana")
# convert_list = list(tuple_data)
# convert_list.append("Cherry")
# data = tuple(convert_list)
# print(data, type(data))



# # remove duplicates in list:
# data = ["Apple", "banana","Apple"]
# duplicate_remove = set(data)
# result = list(duplicate_remove)
# print(result, type(result))


# # find second max number
# number = [2,4,1,5,8]
# dup_remove = list(set(number))
# print(dup_remove,type(dup_remove),dup_remove[-2])


# # Add numbers in a list
# a = [1,3,4]
# print(sum(a))



# # find largest number
# number = [2,4,1,5,8]
# print(max(number))
# # or
# result = list(set(number))
# print(result[-1])



# # insert 2nd value with 3
# number = [2,4,1,5,8]
# result = number.insert(1,3)
# print(result)



# Dictionary:
# d = {"a":1, "b":2}
# d["c"]=3
# print(d)

# e = {"c":3}
# d.update(e)
# print(d)

# new = {v:k for k,v in d.items()}
# print(new)




# #factorial:
# n = 4
# fact = 1
# for i in range(1, n+1):
#     fact *= i
# print(fact)


# # even odd numbers 
# even = []
# odd = []
# for i in range(1, 21):
#     if i % 2 == 0:
#         even.append(i)
#         # print(f"{i} is even number")
#     else:
#         odd.append(i)
#         # print(f"{i} is odd number")
# print("even =",even,"odd =", odd )




# # reverse string
# d = "python"
# print(d[::-1])




# # string split
# d = "python is a language"
# words = d.split()
# print(words, len(words))
# replaced = d.replace("a","the")
# print("replace", replaced)




# #fibinnoci
# prev2 = 0
# prev1 = 1

# for i in range(10):
#     new_febi = prev2 + prev1
#     print(new_febi)
#     prev2 = prev1
#     prev1 = new_febi
    
    
# # frequency of letter

# s = "ashok mamillapalli"
# freq = {}
# for i in s:
#     if i in freq:
#         freq[i] += 1
#     else:
#         freq[i] = 1
# print(freq)



# #numpy
# import numpy as np
# arr = np.array([[1,2,4],[3,5,6]])
# new_arr = np.array([1,3,2,3,4,5])
# a = np.array([1,2,3])
# b = np.array([2,3,4])
# print(a+b)
# print(arr)
# print(np.__version__)
# print(arr.shape)
# print(arr.ndim)
# print(arr.size)
# print(arr.sum())
# print(arr.mean())
# print(arr[1][0])
# print(new_arr[1:4])
# print(new_arr[::-1])
# print(new_arr.min())
# print(new_arr.max())
# print(type(new_arr))

# arr = np.array([1,2,3,4])
# x = arr.copy()
# arr[0] = 2
# print(arr)
# print(x)

# x = arr.view()
# arr[0]=3
# print(arr)
# print(x)

# # reshape array
# arr = np.array([1,2,3,4,5,6,7,8,9,10])
# x = arr.reshape(5,2)
# print(x)


# #iterating number of dimensions
# arr = np.array([[[1,2,3],[2,3,4],[1,2,4]],[[3,4,5],[4,3,4],[2,4,2]]])
# print(arr.ndim,arr)
# for x in np.nditer(arr):
#     print(x)


# # pandas

# import pandas as pd
# data = {"name":["Rani", "Ravi", "Rajini"],
#         "age": [27,24,30],
#         "salary": [20000, 50000, 80000]
#         }
# df = pd.DataFrame(data)
# # print(df)
# # print(df["salary"])
# # Adding Column
# df["bonus"] = df["salary"] * 0.1
# # print(df)
# # print(df.loc[1])
# print(df[df["age"]>26])



# import pandas as pd
# data = {
#             "department":["IT","HR","IT","HR"],
#             "salary": [20000,30000,20000,40000]
#         }

# df = pd.DataFrame(data)
# # print(df.groupby("department").mean())
# print(df.min())
# print(df.max())



# # OOPs

# class Car():
    
#     def __init__(self, name, color):
#         self.name = name
#         self.color = color
    
#     def show(self):
#         print(self.name, self.color)
# c1 = Car("BMW", "Black")    
# c1.show()

# class Student:
#     def __init__(self, name):
#         self.name = name
# s = Student("Rani")
# print(s.name)


# class Bank:
#     def __init__(self,balance,year):
#         self.balance = balance
#         self.year = year
#     def show_balance(self):
#         print(f"Your bank account balance is {self.balance}")
#     def account_date(self):
#         print(f"Your account is created in {self.year}")
# b = Bank(50000,"14-03-2026")
# b.show_balance()
# b.account_date()



# # ATM balance:
# class ATM:
#     def __init__(self, balance):
#         self.__balance = balance
#     def deposit(self, amount):
#         self.__balance += amount
#     def show_balance(self):
#         print(self.__balance)
# amt = ATM(1000)
# amt.deposit(500)
# amt.show_balance()

# # inheritance
# class Employee():
#     def __init__(self, name, salary):
#         self.name = name
#         self.salary = salary
#     def show(self):
#         print(self.name, self.salary)

# class Developer(Employee):
#     def role(self):
#         print("Employee is a Developer")
        
# a = Developer("Swathi", "50000")
# a.show()
# a.role()


# Polymorphism:
class UPI():
    def pay(self):
        print("UPI payment")

class CreditCard():
    def pay(self):
        print("Credit card payment")

def payment(method):
    method.pay()
    
payment(UPI())
payment(CreditCard())