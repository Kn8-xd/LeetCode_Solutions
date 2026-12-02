class Solution:
    def reverse(self, x: int) -> int:
        s = -1 if x < 0 else 1
        x = abs(x)
        r = 0
        limit = 2147483648 if s < 0 else 2147483647
        while x:
            d = x % 10
            x //= 10
            if r > limit // 10 or (r == limit // 10 and d > limit % 10):
                return 0
            r = r * 10 + d
        return s*r