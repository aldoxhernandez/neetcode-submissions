class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        numSet = set()
        for num in nums:
            numSet.add(num)


        return len(nums) != len(numSet)

# Input nums = [1, 2, 3, 4]
# length of nums is 4
# so if length of set is 4 then no dupes


# # Input nums = [1, 2, 3, 3]
# length of nums is 4 
# so if length of set is 3 then we have dupes
# len(set) != len(nums) means dupes
