'''
11/30 9:02
'''
class TimeMap:

    def __init__(self):
        self.store = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        # timestamp is increasing
        self.store[key].append((value, timestamp))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        else:
            values = self.store[key]
            N = len(values)

            l = 0
            r = N-1
            latest = ("", -float('inf'))

            while l <= r:
                mid = (l + r) // 2
                if values[mid][1] == timestamp:
                    return values[mid][0]
                elif values[mid][1] < timestamp:
                    l = mid + 1
                    latest = (values[mid] if latest[1] <= values[mid][1] else latest)
                    
                elif values[mid][1] > timestamp:
                    r = mid - 1
                    
            
        return latest[0]
            



            



        
