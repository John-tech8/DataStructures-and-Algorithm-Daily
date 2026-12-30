class Solution:

    def divisible(self, s: str, digit: int) -> bool:
        ans = 0

        # Compute remainder using modular arithmetic.
        for ch in s:
            ans = (ans * 10 + int(ch)) % digit

        # If remainder is 0, the number is divisible.
        return ans == 0

    def divisibleByDigits(self, s: str) -> int:

        # Stores whether a digit (0-9) divides the number.
        divide = [False] * 10

        # 1 divides every number.
        divide[1] = True

        # Check divisibility for digits 2 to 9.
        for digit in range(2, 10):
            if self.divisible(s, digit):
                divide[digit] = True

        result = 0

        # Count digits in the string that divide the number.
        for ch in s:
            if divide[int(ch)]:
                result += 1

        return result