class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
      if len(s) != len(t):
        return False
      sCount = {}
      for char in s: #n
        sCount[char] = sCount.get(char, 0) + 1
      
      for char in t:  #n
        if char not in sCount:
          return False
        sCount[char] -= 1
        if sCount[char] < 0:
          return False
      
      return True


# count S freq in map 
  # loop through t and check if t in sFreq if not then false
    # else remove one t from sFreq
      # loop at end to make sure its empty
# memory, __??? min, time O(n), space O(n) = extra map