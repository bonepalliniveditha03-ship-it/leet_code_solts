class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:

        import math

        def lcm(x, y):
            return x * y // math.gcd(x, y)

        ab = lcm(a, b)
        bc = lcm(b, c)
        ac = lcm(a, c)

        abc = lcm(ab, c)

        low = 1
        high = 2 * 10**9

        while low < high:
            mid = (low + high) // 2

            count = (mid // a + mid // b + mid // c
                     - mid // ab - mid // bc - mid // ac
                     + mid // abc)

            if count < n:
                low = mid + 1
            else:
                high = mid

        return low