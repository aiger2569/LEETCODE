class Solution:
    def isIsomorphic(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        p={}
        mchar=set()
        for c1, c2 in zip(s, t):
            if c1 in p:
                
                if p[c1] != c2:
                    return False
            else:
               
                if c2 in mchar:
                    return False
                p[c1] = c2
                mchar.add(c2)
                
        return True