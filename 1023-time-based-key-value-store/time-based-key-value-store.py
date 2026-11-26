from collections import defaultdict 

class TimeMap:

    def __init__(self):
        self.timemap = defaultdict(list) # key: [(time, value)] 
        

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.timemap[key].append((timestamp, value))
        

    def get(self, key: str, timestamp: int) -> str:
        values = self.timemap[key] # gives a list of (time, value)
        left, right = 0, len(values) - 1 
        res = ""

        # 1, 2, 3, 3, 3, 3, 3, 5
        while left <= right: 
            mid = (left + right) // 2 
            if values[mid][0] <= timestamp: 
                res = values[mid][1]
                left = mid + 1 
            else: 
                right = mid - 1 

        return res 



        
        


# Your TimeMap object will be instantiated and called as such:
# obj = TimeMap()
# obj.set(key,value,timestamp)
# param_2 = obj.get(key,timestamp)