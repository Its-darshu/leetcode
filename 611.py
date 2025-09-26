# Leetcode - 611. 
# Given an integer array nums, return the number of triplets chosen from the array that can make triangles if we take them as side lengths of a triangle.
# date = "2024-10-03"


class Solution(object):
    def triangleNumber(self, nums):
        nums.sort()
        count = 0
        n = len(nums)
        for k in range(n - 1, 1, -1):
            i, j = 0, k - 1
            while i < j:
                if nums[i] + nums[j] > nums[k]:
                    count += j - i
                    j -= 1
                else:
                    i += 1
        return count

# Test the solution
if __name__ == "__main__":
    solution = Solution()
    print(solution.triangleNumber([2, 2, 3, 4]))  
    print(solution.triangleNumber([4, 2, 3, 4]))  
    print(solution.triangleNumber([1, 2, 3]))
