class MyLinkedList:

    def __init__(self,val=None,nxt=None,l=0):
        self.val = val
        self.next = nxt
        self.length = l

    def get(self, index: int) -> int:
        if index>=self.length:
            return -1
        curr = self
        for i in range(index+1):
            curr = curr.next
        return curr.val

    def addAtHead(self, val: int) -> None:
        head = MyLinkedList(val,nxt=self)
        tmp = self.next
        self.next=head
        head.next=tmp
        self.length+=1
    def addAtTail(self, val: int) -> None:
        curr = self
        while curr.next is not None:
            curr = curr.next
        curr.next=MyLinkedList(val)
        self.length+=1

    def addAtIndex(self, index: int, val: int) -> None:
        if index>self.length:
            return
        curr = self
        for i in range(index):
            curr = curr.next
        restOfList = curr.next
        curr.next=MyLinkedList(val,restOfList)
        self.length+=1

    def deleteAtIndex(self, index: int) -> None:
        if index>= self.length:
            return
        curr = self
        for i in range(index-1):
            curr=curr.next
        if curr.next is None:
            return
        restOfList = curr.next.next
        curr.next = restOfList
        self.length-=1



# Your MyLinkedList object will be instantiated and called as such:
# obj = MyLinkedList()
# param_1 = obj.get(index)
# obj.addAtHead(val)
# obj.addAtTail(val)
# obj.addAtIndex(index,val)
# obj.deleteAtIndex(index)