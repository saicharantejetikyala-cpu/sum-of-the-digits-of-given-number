num = int(input("Enter a number to add the digits: "))
sum = 0
while num!=0:
    remainder = num%10
    sum = sum + remainder
    num = num//10
print(f"The sum of digits of given number is {sum}!!!!")

