class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counts = {}
        for s in strs:
          sorted_words = ''.join(sorted(s))
          key = tuple(sorted_words)
          if key not in counts:
            counts[key] = []
          counts[key].append(s)
        return list(counts.values())
