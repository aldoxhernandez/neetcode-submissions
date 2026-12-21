class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        seen = {}
        for index, num in enumerate(nums):
          complement = target - num
          if complement in seen:
            return [seen[complement], index]
          seen[num] = index


  # input is array of nums
    # output is array of index of target nums
    # create a map { number: index } 
    # loop through nums
      # check if curr target  - num is a complement or in the seen if yes return curr num index and complement index
      # if not add curr num and index to seen
