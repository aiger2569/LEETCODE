class Solution:
    def secondHighest(self, s: str) -> int:
        d=0
        c=dict()
        for i in s :
            if i.isnumeric():
                c[int(i)]=c.get(int(i),0)+1
        if len(c)<2:
            return -1
        return sorted(c.keys())[-2]
