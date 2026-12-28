class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stck = []
        largest = 0
        for i, height in enumerate(heights):
            currIndex = i
            if not stck:
                stck.append([height, i])
                continue
            while stck and height < stck[-1][0]:
                h, index = stck.pop()
                curr = h * (i - index)
                largest = max(largest, curr)
                currIndex = index
            stck.append([height, currIndex])

        n = len(heights)
        while stck:
            h, index = stck.pop()
            curr = h * (n - index)
            print(curr)
            largest = max(largest, curr)
        
        return largest
