'''#COUNT DIGITS
n = int(input()) 
count = 0
while n>0:
    n = n//10
    count+=1  
print(count)

#REVERSE INTEGER
x = int(input())
rev_num = 0
while x>0:
    temp = x % 10
    rev_num = rev_num * 10 + temp
    x = x//10
print(rev_num)'''

#Palindrome number
x = int(input())
original = x
rev_num = 0
while x > 0:
    temp = x % 10
    rev_num = rev_num * 10 + temp
    x = x // 10
print(rev_num)
if original == rev_num:
    print("true")
else:
    print("false")
        
