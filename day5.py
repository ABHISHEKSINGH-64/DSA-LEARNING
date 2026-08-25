arr = [5, 8, 3, 7, 4]
prefixsum = 0
for i in range(0, len(arr)):
    prefixsum += arr[i]
    arr[i] = prefixsum
print(arr)


arr = [15, -2, 2, -8, 1, 7, 10, 23]

prefixsum = 0

for i in range(len(arr)):
    prefixsum += arr[i]
    arr[i] = prefixsum

print(arr)




arr = [5, 5, 2, 3, 5, 4, 5, 5, 5, 5]

count = 0
element = 1

for i in range(len(arr)):

    if count == 0:
        element = arr[i]

    if arr[i] == element:
        count += 1
    else:
        count -= 1

    print(element)

print("Majority element:", element)


arr = [7, 1, 5, 3, 4]

element = arr[0]
max_dif = 0

for i in range(1, len(arr)):

    if arr[i] < element:
        element = arr[i]

    dif = arr[i] - element

    if dif > max_dif:
        max_dif = dif

print(max_dif)


