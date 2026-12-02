class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        num_set = set(nums)
        ans =0
        for i, num in enumerate(nums):
            if num in num_set:
                cur = num
                left = cur-1
                right = cur+1
                count =1
                while left in num_set:
                    num_set.remove(left)
                    left -=1
                    count+=1
                while right in num_set:
                    num_set.remove(right)
                    right+=1
                    count+=1
                num_set.remove(cur)
                ans = max(ans, count)
        
        return ans
            