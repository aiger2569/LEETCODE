class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        freq={}
        d=[]
        for ch in arr:
            freq[ch]=freq.get(ch,0)+1
        for ch in freq:
            if freq[ch]==1:
                d.append(ch)
        if k>len(d):
            return ""
        return d[k-1]               