class Solution(object):
    def reverse(self, x):
        MAX_INT = 2**31 - 1
        MIN_INT = -2**31
        
        is_negative = x < 0
        num = abs(x)
        reversed_num = 0

        while num > 0:
            digit = num % 10
            num //= 10
            reversed_num =                        (reversed_num) * 10 +                 digit
        if is_negative:
            reversed_num = -                      reversed_num

        if reversed_num > MAX_INT or             reversed_num < MIN_INT:
            return 0
            
        return reversed_num
            
            
            
        