class Solution:

    def modulo(self, d, b):
        mod = 0

        # calculate (b mod d) to make b in range 0 <= b < d
        for i in range(len(b)):
            mod = (mod * 10 + int(b[i])) % d

        return mod

    def getLastDigit(self, a, b):
        n = len(a)
        m = len(b)

        # exponent is 0
        if m == 1 and b[0] == '0':
            return 1

        # base is 0
        if n == 1 and a[0] == '0':
            return 0

        # last digits follow a cycle of length 4, so use b % 4
        exp = 4 if self.modulo(4, b) == 0 else self.modulo(4, b)

        res = int(a[n - 1])**exp
        return res % 10