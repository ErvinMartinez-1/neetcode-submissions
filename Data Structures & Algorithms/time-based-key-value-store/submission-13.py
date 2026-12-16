class TimeMap:

    def __init__(self):
        self.hMap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if not key in self.hMap:
            self.hMap[key] = []
        self.hMap[key].append([timestamp, value])

    def get(self, key: str, timestamp: int) -> str:
        if not key in self.hMap:
            return ""

        values = self.hMap[key]
        l, r = 0, len(values) - 1

        answer = ""
        while l <= r:
            m = (l + r) // 2
            if values[m][0] == timestamp:
                return values[m][1]
            elif values[m][0] < timestamp:
                answer = values[m][1]
                l = m + 1
            else:
                r = m - 1
        
        return answer