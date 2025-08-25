
#---find second largest no
# num=[1,2,3,4,5,6]
# max=0
# prev=0
# for i in num:
#     if i>max:
#         prev=max
#         max=i
# print(prev)

# --reverse witout using slicing or inbuilt funtion
# a="ankit"
# b=""
# res=[]
# for i in a:
#     res.append(i)
# for j in range(len(res)-1,-1,-1):
#     b+=res[j]
# print(b)



# ---maximum frequency using hashing
# def elementOne(list):
#     freq={}
#     for num in list:
#         freq[num]=freq.get(num,0)+1
#     maxcount=max(freq.values())
#     for key,value in freq.items():
#         if maxcount==value:
#             return key
# bheli=[1,2,3,4,5,2,3,3,4,4,4,4,4]
# print(elementOne(bheli))
# -----palindrome  
# print("ankit")
# def palindrom(s):
#     a=len(s)-1
#     b=0
#     while(b<a):
#         if s[b]!=s[a]:
#             return False
#         b=b+1
#         a=a-1
#     return True

# strs="madam"
# res=palindrom(strs)
# print(res)

#---stack implementaion 

# class stack:
#     def __init__(self):
#         self.items=[]
#     def push(self,item):
#         self.items.append(item)
#     def pop(self):
#         if not self.is_empty():
#              self.items.pop()
#         return "stack is empty"

       
#     def peak(self):
#         if not self.is_empty():
#             return self.items[-1]
#         return "stack is empty"
#     def is_empty(self):
#         return len(self.items)==0
#     def size(self):
#         return len(self.items)
    
# s=stack()
# s.push(10)
# s.push(20)
# s.push(34)
# s.push(40)
# print(s.peak())
# print(s.pop())
# print(s.is_empty())

#----count vowel in a string
# strr="ankit"
# vowel="aeiouAEIOU"
# cout=0
# for i in strr:
#     if i in vowel:
#         cout+=1
# print(cout)
   
# import numpy as np

# l1=[1,2,3,4]
# l2=[4,5,6,7]
# arr1=np.asarray(
#    [l1,l2])

# print(arr1)
# print(arr1[1][::-1])
# # def sqrt(x):
# #     return x**2

# arr=np.array([1,2,3,4,7,8,5,5])
# print(np.unique(arr))
# print(arr[arr%2==0])
# print(np.where(arr%2==0,"even","odd"))
# print(np.absolute(arr))




# print(np.where(np.array(range(0,10,1))%2==0,f"even : {np.indices()}","odd"))
# print(sqrt(arr))
# print(arr)
# max=0
# min=100
# for i in arr:
#     if(i>max):
#         max=i
#     if(i<min):
#         min=i
# print(f"max is {max} and min is {min} {arr.mean()} ")


# def ispalindrom(s):
    
#     i=0
#     j=len(s)-1
#     while(i<j):
#         if(s[i]!=s[j]):
#             return False
           
       
#         i+=1
#         j-=1
#     return True

# print(ispalindrom("nitin"))

# list=[1,2,3,4,5,3,45,3]
# freq={}
# for i in list:
#     freq[i]=freq.get(i,0)+1

# for key,val in freq.items():
#     if val>2:
#         print(val)



# def two_sum(nums,target):
#     lookup={}
#     for i,num in enumerate(nums):
#         comp=target-num
#         if comp in lookup:
#             return [lookup[comp],i]
#         lookup[comp]=i
# print(two_sum([1,2,3,4,5,3],6))


# a=[1,2,3,4,5,6,7,8,9]
# print([x for x in range(0,100) if x%2!=0])

# arr=np.asarray(
#    [l1])
# print(arr.size)
# print(arr.shape)
# print(arr.reshape(-1,2))

# print(np.zeros([2,3],int))

# print(np.array([range(0,10,2),range(10,20,2)]))

# print(np.linspace(1,10,4))

# a=np.array(l1)
# b=np.array(l2)
# print(ab)

#---lindlist implimentation
# class Node:
#     def __init__(self,data):
#         self.data=data
#         self.next=None

# class Linkdlist:
#     def __init__(self):
#         self.head=None
#     def insert_at_beg(self,data):


# ---decorator
# def decorator(fun):
#     def wrapper(*args,**kargs):
#         print("Hello Bhai")
#         fun(*args,**kargs)
#         print("kais hai")
#     return wrapper

# @decorator
# def ptr(s):
#     print(s)

#ptr("ankit")

import threading
import time

# def print_number(n):
#     for i in range(0,n):
#         print(i)
        
# def print_charector(s):
#     for i in s:
#         print(i)
        
# t1=threading.Thread(print_number(5))
# t2=threading.Thread(print_charector("ankit"))

# t1.start()
# t2.start()

# t1.join()
# t2.join()

# print("done")


# def work():
#     print("Hello bro")
#     time.sleep(2)
#     print("kaise ho")

# threads=[]
# for i in range(5):
#     t=threading.Thread(target=work)
#     threads.append(t)
#     t.start()

# for t2 in threads:
#     t2.join()


import threading, time
import requests
from bs4 import BeautifulSoup
# def work(num):
#     print(f"Thread {num}: Hello bro")
#     time.sleep(2)
#     print(f"Thread {num}: Kaise ho")

# threads = []
# for i in range(5):
#     t = threading.Thread(target=work, args=(i,))  # pass i
#     threads.append(t)
#     t.start()

# for t2 in threads:
#     t2.join()

def Scrap(url):
    print("Scrappin..")
    res=requests.get(url=url,timeout=5)
    soap=BeautifulSoup(res.text,"html.parser")
    print(soap.title.string if soap.title else "No title found")
   
urls=['https://ankitsir.pythonanywhere.com','https://tipl.in']
start=time.time()
threads=[]
for url in urls:
    t=threading.Thread(target=Scrap,args=(url,))
    threads.append(t)
    t.start()
for i in threads:
    i.join()

print(f"\n⏱️ Finished in {time.time() - start:.2f} seconds")












    

    

    



   
