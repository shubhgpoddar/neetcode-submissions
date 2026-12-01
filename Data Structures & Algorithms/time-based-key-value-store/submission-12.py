class TimeMap:
    ''' solved independently'''

    def __init__(self):
        self.store = defaultdict(list)
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        self.store[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if not self.store[key]:
            return ""
        
        values = self.store[key]
        N = len(values)
        L = 0
        R = N-1
        res = ""

        while L<=R:
            mid = (L+R)//2
            if values[mid][1] <= timestamp:
                res = values[mid][0]
                L = mid + 1
            else:
                R = mid - 1

        return res
