class Solution {
    public int lengthOfLongestSubstring(String s) {
        int res = 0;
        int l = 0;
        Set<Character> lset = new HashSet<>();
        for(int r = 0; r < s.length(); r++)
        {
            char cur = s.charAt(r);
            while(lset.contains(cur))
            {
                lset.remove(s.charAt(l));
                l++;
            }
            
            lset.add(s.charAt(r));
            res = Math.max(res, r - l + 1);
        }

        return res; 
        
    }
}
