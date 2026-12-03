class TimeMap:

    def __init__(self):
        self.map={}  

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.map:
            self.map[key]=[]
        self.map[key].append((timestamp,value))


    def get(self, key: str, timestamp: int) -> str:
        if key not in self.map:
            return ""
        l=0
        r=len(self.map[key])-1
        while l<=r:
            mid=(l+r)//2
            x=self.map[key][mid][0]
            if x==timestamp:
                return self.map[key][mid][1]
            elif x>timestamp:
                r=mid-1
            else :
                l=mid+1
        return self.map[key][r][1] if r>=0 else ""
