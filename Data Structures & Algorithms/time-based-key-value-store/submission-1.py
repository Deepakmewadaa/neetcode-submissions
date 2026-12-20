class TimeMap:

    def __init__(self):
        self.d = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.d :
            self.d[key] = [[value, timestamp]]
        else:
            self.d[key].append([value, timestamp])

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.d:
            return ""
        val = self.d[key]
        ans = ""
        l, r = 0, len(val)-1
        while l<=r:
            mid = (l+r)//2
            if val[mid][1] <= timestamp:
                ans = val[mid][0]
                l=mid+1
            else:
                r=mid-1
        return ans