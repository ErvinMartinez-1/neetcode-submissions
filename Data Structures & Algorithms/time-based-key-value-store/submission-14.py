class TimeMap:

    def __init__(self):
        self.hMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if not key in self.hMap:
            self.hMap[key] = []
        self.hMap[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if not key in self.hMap:
            return ""
        l, r = 0, len(self.hMap[key]) - 1

        value = None
        while l <= r:
            m = (l+r) // 2
            curr_timeStamp = self.hMap[key][m][1]
            if curr_timeStamp <= timestamp:
                value = self.hMap[key][m][0]
                l = m + 1
            else:
                r = m - 1
        
        return "" if value is None else value

