class Solution:
    def countBits(self, n: int) -> List[int]:
        res = [0] * (n + 1)

        for i in range(n + 1):
            val = i

            while val:
                if val & 1:
                    res[i] += 1
                val >>= 1
        return res

        