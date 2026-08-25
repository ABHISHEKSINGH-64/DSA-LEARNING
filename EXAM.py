# n = 9875

# while n >= 10:
#     total = 0

#     while n > 0:
#         digit = n % 10
#         total = total + digit
#         n = n // 10

#     n = total

# print(n)

# arr = [4, 5, 1, 2, 1, 4, 5, 7]
# freq = {}
# for num in arr:
#     if num in freq:
#         freq[num] += 1
#     else:
#         freq[num] = 1
# for num in freq:
#     if freq[num] == 1:
#         print(num)
#         break
        

# arr = [1, 0, 2, 0, 3, 4]
# j = 0
# for  i in range(0, len(arr)):
#     if arr[i] !=0:
#         arr[i],arr[j] = arr[j], arr[i]
#         j +=1
# print(arr)
    
arr = [1, 3, 5, 2, 2]
prefix_sum = 0
suffix_sum =0
for i in range(0,len(arr)):
    prefix_sum += arr[i]
    suffix_sum += arr[len(arr)-1-i]
    if prefix_sum == suffix_sum:
        print(i)
        break




