class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        ab = math.lcm(a,b)
        bc = math.lcm(b,c)
        ac = math.lcm(a,c)
        abc = math.lcm(a,b,c)

        def f(k):
            return (k//a)+(k//b)+(k//c)-(k//(ab))-(k//(ac))-(k//(bc))+(k//(abc))
        
        lo = min(a,b,c)
        hi = n*lo
        r = hi
        while lo <= hi:
            m = (lo+hi)//2
            if f(m) >= n:
                r = m
                hi = m-1
            else:
                lo = m+1
        return r