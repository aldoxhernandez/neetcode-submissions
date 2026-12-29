class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
      l = 0
      r = len(numbers) - 1
      while l < r:
        curr = numbers[l] + numbers[r]
        if curr > target:
          r -= 1
        elif curr < target:
          l += 1
        else:
          return [l + 1, r + 1]

        
        # Input: numbers = [1,2,3,4], target = 3
      #                    L = 1  R = 4 = 7 and 7 is bigger than 4 so we need R to come down return i + 1
