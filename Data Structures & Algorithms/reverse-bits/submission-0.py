class Solution:
    def reverseBits(self, n: int) -> int:
        binary = ""
        for i in range(32):
            if n & 1:
                binary += "1"
            else:
                binary += "0"
            n >>= 1

        print(binary)
        res = 0

        for i in range(32):
            if binary[i] == "1":
                res += 2 ** (31 - i)

        return res
            


        