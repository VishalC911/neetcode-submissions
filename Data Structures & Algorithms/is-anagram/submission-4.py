class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        letter_count_s = {}
        letter_count_t = {}
        for letter in range(len(s)):
            #create a key for new letter if not increment that key by 1
            letter_count_s[s[letter]] = letter_count_s.get(s[letter], 0) + 1
            letter_count_t[t[letter]] = letter_count_t.get(t[letter], 0) + 1
        return letter_count_s == letter_count_t

