class Solution:
    def findLHS(self, nums: list[int]) -> int:
        res=0
        f=defaultdict(int)
        for num in nums:
            f[num]+=1
        for num in f:
            if num+1 in f:
                res=max(res, f[num]+f[num+1])
        return res