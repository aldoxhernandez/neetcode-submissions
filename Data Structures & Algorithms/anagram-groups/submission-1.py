class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
      res = {}
      for s in strs:
        sorted_letters = sorted(s)
        key = tuple(sorted_letters)
        if key not in res:
          res[key] = []
        res[key].append(s)
      return list(res.values())

# input is array of strings output is array of anagrams in its own array
# create sorted map
# sort strs by keys 
# put all those strs in its respective keys