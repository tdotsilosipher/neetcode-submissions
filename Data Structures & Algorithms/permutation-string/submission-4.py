class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
            return False
        # 26* 0 hashmap, ord(var) - ord('a')
        # check length of s1 in both strings
        s1count, s2count = [0] * 26, [0] * 26
        for i in range(len(s1)):
            s1count[ord(s1[i]) - ord('a')] += 1
            s2count[ord(s2[i]) - ord('a')] += 1
        l = 0
        if s1count == s2count:
            return True
        for r in range(len(s1), len(s2)):
            s2count[ord(s2[l]) - ord('a')] -= 1
            l += 1
            s2count[ord(s2[r]) - ord('a')] += 1
            if s1count == s2count:
                return True

        return False