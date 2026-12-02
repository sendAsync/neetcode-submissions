class Solution:
    def twoSum(self, n: List[int], target: int) -> List[int]:
        l,r = 0, len(n)-1
        while l<r:
            sum = n[l]+ n[r]
            if sum == target:
                return [l+1 ,r+1]
            if sum> target:
                r-=1
            else:
                l+=1
        return [-1,-1]