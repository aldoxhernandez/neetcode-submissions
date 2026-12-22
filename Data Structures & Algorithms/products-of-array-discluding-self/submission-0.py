class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
      res = [1] * len(nums)
      pre = 1
      for i in range(len(nums)):
        res[i] *= pre
        pre *= nums[i]

      post = 1
      for i in range(len(nums) -1, -1, -1):
        res[i] *= post
        post *= nums[i]
      return res

# create res array of len Nums
#  PRE  = everything to the left of i
#  suffix  = everything to the left of i

  # multiply pre by the prev i and then my output array multiplly pre by i?
# nums = [1,2,4,6]
# L = [1,1,2,8]

# R = [48,24,6,1]
#[48,24,6,1]
# [,6]
