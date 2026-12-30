class Solution:

    #neet code
    #break it up into

    # 4#neet 3#code so have the number of characters and read those aftr the delimter

    #what if the word is 10#8#needcode then it will read it properly just reads the 10 after the delimiter

    def encode(self, strs: List[str]) -> str:
        res = ""
        for s in strs:
            res +=  str(len(s)) + "#" + s
        return res


    def decode(self, s: str) -> List[str]:
        res = []
        i = 0

        while i < len(s):
            j = i
            while s[j] != "#":
                j+=1
            length = int(s[i:j])
            #read length num characters
            res.append(s[j+1 : j+1+length])
            i = j+1+length
        return res






    
