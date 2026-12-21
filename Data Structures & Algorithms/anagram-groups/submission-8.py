class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        groups = {}
        for words in strs:
          freq = [0] * 26
          for char in words:
            freq[ord(char) - ord('a')] += 1
          key = tuple(freq)
          if key not in groups:
            groups[key] = []
          groups[key].append(words)
        
        return list(groups.values())