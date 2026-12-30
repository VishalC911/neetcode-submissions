class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        if len(s) != len(t):
            return False
        
        letter_count_s = {}
        for letter in s:
            #create a key for new letter if not increment that key by 1
            letter_count_s[letter] = letter_count_s.get(letter, 0) + 1
        letter_count_t = {}
        for letter in t:
            letter_count_t[letter] = letter_count_t.get(letter, 0) + 1

        return letter_count_s == letter_count_t

