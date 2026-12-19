class Node :
    def __init__(self,key=-1,val=-1,next=None,last = None):
        self.val=val
        self.key=key
        self.next=next
        self.last = last
class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.lf = Node()
        self.mf = Node()
        self.lf.next, self.mf.last = self.mf,self.lf
        self.mapping = {}
       
    
    def remove(self,node=None):
        if not node:
            tmp = self.lf.next
            self.lf.next = self.lf.next.next
        else:
            node.last.next,node.next.last = node.next,node.last
    def insert(self,node):
        
        node.next = self.mf
        node.last = self.mf.last
        self.mf.last.next = node
        self.mf.last = node

    def get(self, key: int) -> int:
        if key in self.mapping:
            
            self.remove(self.mapping[key])
            self.insert(self.mapping[key])        
            return self.mapping[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
        if key in self.mapping:
            self.remove(self.mapping[key])
        n= Node(key,value)
        self.mapping[key]=n
        self.insert(n)
        if len(self.mapping)>self.capacity:
            del self.mapping[self.lf.next.key]
            self.remove(self.lf.next)
        
    
