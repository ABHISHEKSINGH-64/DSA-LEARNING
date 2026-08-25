class Solution:
    def rotate(self, nums, k):
        n = len(nums)
        k = k % n

        
        nums.reverse()

        
        i = 0
        j = k - 1

        while i < j:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1

        
        i = k
        j = n - 1

        while i < j:
            nums[i], nums[j] = nums[j], nums[i]
            i += 1
            j -= 1


class Solution:
    def maxConsecutive(self, arr):
        count = 1
        maximum = 1

        for i in range(1, len(arr)):
            if arr[i] == arr[i - 1]:
                count += 1
            else:
                count = 1

            if count > maximum:
                maximum = count

        return maximum

class Solution:
    def maxConsecutive(self, arr):
        count = 1
        maximum = 1

        for i in range(1, len(arr)):
            if arr[i] == arr[i - 1]:
                count += 1
            else:
                count = 1

            if count > maximum:
                maximum = count

        return maximum



class Solution:
    def singleNumber(self, nums):
        result = 0

        for x in nums:
            result = result ^ x

        return result



class Solution:
    def majorityElement(self, nums):
        candidate = 0
        count = 0

        for x in nums:
            if count == 0:
                candidate = x

            if x == candidate:
                count += 1
            else:
                count -= 1

        return candidate