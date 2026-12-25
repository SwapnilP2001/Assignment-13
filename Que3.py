Num = int(input("Enter a number which you want to check if it is perfect: "))

Sum = 0

for i in range(1, Num):
    if Num % i == 0:
        Sum += i

if Sum == Num:
    print("It is a perfect number.")
else:
    print("Its not a perfect number.")