class TimeMap:
    def __init__(self):
        self.timemap = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.timemap:
            self.timemap[key].append((timestamp, value))
        else:
            self.timemap[key] = [(timestamp, value)]

    def get(self, key: str, timestamp: int) -> str:
        # print(self.timemap)
        values = self.timemap.get(key)
        if values is None:
            return ""

        # perform binary search
        r = len(values) - 1
        l = 0
        while (l <= r):
            mid = l + (r - l) // 2

            if values[mid][0] == timestamp:
                return values[mid][1]
            if values[mid][0] < timestamp:
                l = mid + 1
            else:
                r = mid - 1
        return values[r][1] if r >= 0 else ""
