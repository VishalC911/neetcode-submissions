class Solution:

    def encode(self, strs: List[str]) -> str:
        comb = ''
        for s in strs:
            comb += s + '|'  
        return comb


    def decode(self, s: str) -> List[str]:
        if not s:
            return []
        return s.split('|')[:-1]
    
