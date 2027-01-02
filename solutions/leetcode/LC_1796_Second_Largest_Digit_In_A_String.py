# Solution for 1796. Second Largest Digit in a String
# Platform: LeetCode
# Date: 2027-01-02
#


class Solution:
    def secondHighest(self, s: str) -> int:
        digits = set()
        for ch in s:
            if ch.isdigit():
                digits.add(int(ch))
        digits = list(digits)
        if digits and len(digits) > 1:
            digits.sort(reverse=True)
            return digits[1]
        return -1


class Solution:
    def secondHighest(self, s: str) -> int:
        lr = -1
        slr = -1
        for ch in s:
            if ch.isdigit():
                num = int(ch)
                if num > lr:
                    slr = lr
                    lr = num
                elif num > slr and num < lr:
                    slr = num
        return slr
