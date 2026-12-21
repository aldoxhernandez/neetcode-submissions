class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for n in nums:
          counts[n] = counts.get(n, 0) + 1
        frequency = [[] for i in range(len(nums) + 1) ] 
        
        for num, freq in counts.items():
          frequency[freq].append(num)
        res = []
        
        for i in range(len(nums), -1, -1):
          if frequency[i]:
            for n in frequency[i]:
              res.append(n)
              if len(res) == k:
                return res

# {7: 3, 5: 2, 9: 1}
# slot (count):   0    1    2    3    4    5    6
# buckets:       []   [9]  [5]  [7]  []   []   []