class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        counts = {}
        for s in strs:
          freq = [0] * 26
          for c in s:
            freq[ord(c) - ord('a')] += 1
          key = tuple(freq)
          if key not in counts:
            counts[key] = []
          counts[key].append(s)
        return list(counts.values())
