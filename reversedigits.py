class Solution:
	def reverseDigits(self, n: int) -> int:
		# Code here
		n=str(n);
		return int (n[::-1])