class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        freq = {}
        for n in nums:
          freq[n] = freq.get(n, 0) + 1
        sorted_freq = sorted(freq, key=lambda n: freq[n], reverse=True)
        return sorted_freq[:k]