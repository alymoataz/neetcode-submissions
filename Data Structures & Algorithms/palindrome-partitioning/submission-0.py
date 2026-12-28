from typing import List


class Solution:

  def partition(self, s: str) -> List[List[str]]:
    res = []
    part = []

    def is_palindrome(l: int, r: int) -> bool:
      while l < r:
        if s[l] != s[r]:
          return False
        l += 1
        r -= 1
      return True

    def backtrack(start: int):
      # Base case: reached the end of the string
      if start == len(s):
        res.append(part.copy())
        return

      for end in range(start, len(s)):
        if is_palindrome(start, end):
          part.append(s[start : end + 1])
          backtrack(end + 1)
          part.pop()  # backtrack

    backtrack(0)
    return res