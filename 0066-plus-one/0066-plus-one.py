class Solution(object):
    def plusOne(self, digits):
        result = int("".join(map(str,digits)))
        result +=1 
        digits = list(map(int,str(result)))
        return digits
