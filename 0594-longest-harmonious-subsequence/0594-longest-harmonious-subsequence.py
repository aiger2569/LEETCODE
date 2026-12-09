class Solution:
    def findLHS(self, nums: list[int]) -> int:
        n=len(nums)
        res=0
        nums.sort()
        l,r=0,1
        while r<n:
            d=nums[r]-nums[l]
            if d==1:
                res=max(res,r-l+1)
            if d<=1:
                r+=1
            if d>1:
                l+=1
        return res