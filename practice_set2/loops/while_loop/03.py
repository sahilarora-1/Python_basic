#reverse a number 123 using a while loop

num=123
temp=num
rev=0
while num>0:
    digit=num%10
    num=num//10
    rev=rev*10+digit
print(rev)