class TimeMap:

    def __init__(self):
        self.storage = {} # storage[key] = hashmap[timestamp]->value

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key in self.storage:
            self.storage[key][timestamp]=value
        else:
            self.storage[key] = {timestamp:value}
        # print(self.storage)


    def get(self, key: str, timestamp: int) -> str:
        if key in self.storage:
            
            mxi = -1
            keys = list(self.storage[key].keys())
            # print(keys)
            l,r  = 0,len(keys)-1
            while l<=r:
                m = (l+r)//2
                
                if keys[m] == timestamp:
                    return self.storage[key][keys[m]]
                elif keys[m]>timestamp:
                    r=m-1
                else:
                    mxi=keys[m]
                    l=m+1
                
            if mxi!=-1:
                return self.storage[key][mxi]
            else:
                return ""
        return ""
