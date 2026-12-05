class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = {}
        for n in nums:
            counts[n] = counts.get(n, 0) + 1
        countTuples = []
        for count, v in counts.items():
            countTuples.append((count, v))
        countTuples.sort(key=lambda x: -x[1])
        res = [count for count,_ in countTuples]
        return res[:k]