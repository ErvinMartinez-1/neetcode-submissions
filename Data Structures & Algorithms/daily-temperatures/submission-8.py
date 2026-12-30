class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        result = [0] * len(temperatures)
        stck = []
        for i in range(len(temperatures) - 1, -1, -1):
            while stck and stck[-1][0] <= temperatures[i]:
                stck.pop()
            if not stck:
                stck.append([temperatures[i], i])
                continue
            future_day = stck[-1][1] - i
            print(future_day)
            result[i] = future_day
            stck.append([temperatures[i], i])
        
        return result
            