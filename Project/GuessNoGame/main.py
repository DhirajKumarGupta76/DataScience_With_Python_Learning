import random

n=random.randint(1,100);
a=-1;
guess=0;
while(a!=n):
     
    guess+=1
    a=int(input("Enter the pridicted number "))
    if(a>n):
      print("Lower no. please")
    else:
       print("Higher No. please")


print(f"random no is {n}")

print(f"you have guesed the no. corrctly in {guess} attemped")

    
    
   
    
    
    
