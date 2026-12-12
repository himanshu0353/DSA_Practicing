class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        hashmap = {}

        for num in nums:
            hashmap[num] = hashmap.get(num, 0) + 1

        sorted_key = sorted(hashmap, key=hashmap.get, reverse=True)

        return sorted_key[:k]
