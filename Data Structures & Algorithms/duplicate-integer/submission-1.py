class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        seen = set()
        for num in nums:
            if num in seen:
                return True
            else:
                seen.add(num)
        return False


        # return len(nums) != len(seen)

# Input nums = [1, 2, 3, 4]
# length of nums is 4
# so if length of set is 4 then no dupes


# # Input nums = [1, 2, 3, 3]
# length of nums is 4 
# so if length of set is 3 then we have dupes
# len(set) != len(nums) means dupes
