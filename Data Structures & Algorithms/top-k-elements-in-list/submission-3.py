class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        count = collections.Counter(nums)
        bucket = [[] for i in range(len(nums) + 1)]
        
        for key, val in count.items():
            bucket[val].append(key)
        result = []
        for i in range(len(bucket) - 1, -1, -1):
            for val in bucket[i]:
                result.append(val)
                if len(result) == k:
                    return result
                