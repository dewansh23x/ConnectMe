import random
comp=random.randint(0,100)
user=int(input("enter your choice"))
avg=int((comp+user)/2)
if abs(comp-avg)>=abs(user-avg):
 print(f"you win computer choice {comp} and ur choice {user} avg is {avg}")
else :
 print(f"you lose computer choice {comp} and ur choice {user} and avg is {avg}")
 