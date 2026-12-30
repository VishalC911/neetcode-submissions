class Solution:

    def encode(self, strs: List[str]) -> str:
        enc = ''
        for word in strs: 
            #store len of word 
            len_word = str(len(word))
            enc += len_word + '#' + word 
        
        # 5#Hello5#World
        return enc 


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != '#':
                j += 1
            length = int(s[i:j])
            i = j + 1
            j = i + length
            res.append(s[i:j])
            i = j

        return res
            
       

        

