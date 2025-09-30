# 2221. Find Triangular Sum of an Array
class Solution(object):
    def triangularSum(self, nums):
        while len(nums) > 1:
            newNums = [(nums[i] + nums[i+1]) % 10 for i in range(len(nums)-1)]
            nums = newNums
        return nums[0]

if __name__ == "__main__":
    print(Solution().triangularSum([1,2,3,4,5]))  
    print(Solution().triangularSum([5]))  
    print(Solution().triangularSum([1,2,3]))
        