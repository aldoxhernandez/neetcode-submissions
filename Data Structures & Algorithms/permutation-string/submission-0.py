class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:
        if len(s1) > len(s2):
          return False
        s1_count = {}
        window = {}
        l = 0
        
        for i in range(len(s1)):
          s1_count[s1[i]] = s1_count.get(s1[i], 0) + 1 
          window[s2[i]] = window.get(s2[i], 0) + 1
        if s1_count == window:
          return True
        for r in range(len(s1), len(s2)):
          window[s2[r]] = window.get(s2[r], 0) + 1
          window[s2[r - len(s1)]] -= 1
          if window[s2[r - len(s1)]] == 0:
            del window[s2[r - len(s1)]]
          if s1_count == window:
            return True
        return False
          
        

