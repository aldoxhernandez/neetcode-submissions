class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        frequency = [[] for i in range(len(nums) + 1)]
        count = {}
        for n in nums:
          count[n] = count.get(n, 0) + 1
        # {7: 2}
        for n, freq in count.items():
          frequency[freq].append(n)
          
        res = []
        for i in range(len(frequency) -1, 0, - 1):
            for n in frequency[i]:
              res.append(n)
              if len(res) == k:
                return res

        