class Solution {
    public boolean isPalindrome(String s) {
        int l = 0;
        int r = s.length() - 1;
        s = s.toLowerCase();
        while(l < r)
        {
            if(!Character.isLetterOrDigit(s.charAt(l)))
            {
                l+=1;
                continue;
            }
            if(!Character.isLetterOrDigit(s.charAt(r)))
            {
                r-=1;
                continue;
            }
            if(s.charAt(r) != s.charAt(l))
            {
                return false;
            }
            
            l+=1;
            r-=1;
        }
        return true;
    }
}
