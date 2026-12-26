class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        res = 0
        for n in seen:  
          if n - 1 not in seen:
            streak = 1
            while n + streak in seen:
              streak += 1
            res = max(streak, res)

        return res