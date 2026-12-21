class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
      counts = {}
      for n in nums:
        counts[n] = counts.get(n, 0) + 1
      buckets = [[] for i in range(len(nums) + 1)]
      
      for num, freq in counts.items():
        buckets[freq].append(num)
      res = []
      for i in range(len(buckets) -1, 0, -1):
        for n in buckets[i]:
          res.append(n)
          if len(res) == k:
            return res

# {7: 3, 5: 2, 9: 1}
# 0  1  2  3  4  5  6
# [] [9] [5] [7] [0] [0] [0]
