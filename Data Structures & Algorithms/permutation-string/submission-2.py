class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
          return False
        s1_count = {}
        window = {}
        for i in range(len(s1)):
          s1_count[s1[i]] = s1_count.get(s1[i], 0) + 1
          window[s2[i]] = window.get(s2[i], 0) + 1
        
        if s1_count == window:
          return True
        for r in range(len(s1), len(s2)):
          window[s2[r]] = window.get(s2[r], 0) + 1
          start = s2[r - len(s1)]
          window[start] -= 1
          if window[start] == 0:
            del window[start]
        
          if s1_count == window:
            return True

        return False
