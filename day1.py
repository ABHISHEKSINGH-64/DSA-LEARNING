n = 4513
count = 0
while n > 0:
    n = n // 10
    count += 1
print (count)  


n = 5413
sum = 0

while n > 0:
    digit = n % 10
    sum = sum + digit
    n = n // 10
print (sum)


n = 4513
product = 1

while n > 0:
    digit = n % 10 
    product = product * digit 
    n = n // 10
print (product)




n = 4531
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

print(reverse)



n = 121
original = n
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

if original == reverse:
    print(True)
else:
    print(False)


n = 153
original = n
temp = n
count = 0

while temp > 0:
    count += 1
    temp = temp // 10

sum = 0 
temp = n 
while temp > 0:
    digit = temp % 10
    sum = sum + digit ** count
    temp = temp // 10

if sum == original:
        print(True)
else:
        print(False)

n = 4513
sum = 0 
while n > 0 :
    digit = n % 10

    if digit % 2 == 0:
        sum = sum + digit



    n = n // 10
print(sum)


n = 4531
sum = 0

while n > 0:
    digit = n % 10

    if digit % 2 != 0:
        sum = sum + digit

    n = n // 10

print(sum)


n = 1221 
reverse = 0
original = n
while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10
    if original == reverse:
        print(True)
    else:
        print(False)


n = 370
original = n
temp = n
count = 0

while temp > 0:
    count += 1
    
    temp = temp // 10

sum = 0 
temp = n 
while temp > 0:
    digit = temp % 10
    sum = sum + digit ** count
    temp = temp // 10

if sum == original:
        print(True)
else:
        print(False)
   




a = [3, 6, 7, 1, 4, 5]

smallest = a[0]
secondSmallest = a[1]

for i in range(2, len(a)):
    if a[i] < smallest:
        secondSmallest = smallest
        smallest = a[i]
    elif a[i] < secondSmallest:
        secondSmallest = a[i]

print(secondSmallest)


arr = [67, 32, 9, 54, 76]
temp = arr[0]
for i in range(0, len(arr) -i, +i):
    temp = arr[i]
    arr[i] = arr[i + 1]
    arr[i - 1] = temp

print(arr)


