class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s)!= len(t):
            return False
        count = [0] * 26
        
        for character in range(len(s)):
            count[ord(s[character])- ord('a')] +=1
            count[ord(t[character])- ord('a')] -=1
        
        for value in count:
            if value!= 0:
                return False
        return True