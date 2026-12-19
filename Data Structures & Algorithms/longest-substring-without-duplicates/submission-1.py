class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        charSet = set()
        l = 0
        result = 0
        for character in range(len(s)):
            while s[character] in charSet:
                charSet.remove(s[l])
                l+=1
            charSet.add(s[character])
            result = max(result,character - l +1)
        return result