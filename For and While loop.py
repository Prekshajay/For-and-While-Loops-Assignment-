import time

print ("Odd numbers fron 1 - 100 are ...")
for x in range(1,100+1):
 if x % 2 == 1:
     print (x)

print ("Even numbers fron 1 - 100 are ...")
x=1
while x <=100:
 if x % 2 == 0:
     print (x)

 x=x+1

run_again= "yes"
while run_again == "yes":
    i = 2
    while i <= 100:
        print (i)
        i = i + 2
    run_again = input("Do you want to see code again? (yes/no): ")

import time
for second in range (10,0,-1):
    print (second)
    time.sleep(1)
print("Happy New Year!")

