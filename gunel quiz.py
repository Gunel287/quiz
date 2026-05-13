#tapsiriq 1
'''x=float(input("x-i daxil et"))
y=float(input("y-i daxil et"))
if (x**2+y**2<=1 and y>=6*x**2 and y>=0.5 and y>=abs(2*x)):
    print("oblasta daxildir")
else:
    print("oblasta daxil deyil")'''
#tapsiriq 2
'''def uzunluq(n):
    say=0
    while n>0:
        say+=1
        n//=10
    if say==1:
     return True
def cemm(a):
 cem=0
 cehd=0
 copy=a
 while copy>0:
  while a>0:
    k=a%10
    cem+=k
    a//=10
  return cem
  if uzunluq(cemm(a))==True:
   break
 copy//=10
while True:
 a=int(input())
 print(cemm(cem))'''
#tapsiriq 3
'''def ikilik(x):
    say=0
    while x>0:
        qaliq=x%2
        if qaliq==1:
            say+=1
        return say
from random import*
n=int(input())
a=[randint(0,100)for i in range(n)]
for i in range(len(a)):
    x=a[i]%10
if x==ikilik(a[i]):
        print("guzgu ededidir")
else:
        print("guzgu ededi deyil")'''
#tapsiriq 5
'''a=int(input("10dan boyuk ve ya beraber eded daxil et"))
b=int(input("daxil et"))
list=[]
def pilleli(x):
    say=0
    copy=x
    while x>0:
     ferq=(x%10)-((x//10))%10
     if abs(ferq)!=1:
      return False
     else:
      return True
    x//=10
for i in range(a,b):
    if pilleli(i)==True:
        list+=[i]
print(f"[{a},{b}] intervalindaki pilleli ededler:{list}")'''

