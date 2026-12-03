from collections import Counter
class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        count_s1 = Counter(s1)
        count_s2 = Counter(s2)

        if len(s1) > len(s2):
            return False
        if len(s1) == len(s2):
            if count_s1 == count_s2 :
                return True
            else:
                return False

        l = 0 
        r = len(s1)-1
        while r < len(s2):
            sub_string = s2[l:r+1]
            if Counter(sub_string) == count_s1:
                return True
            else :
                l += 1
                r += 1
        return False 
        

