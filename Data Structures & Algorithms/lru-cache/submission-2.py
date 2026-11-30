class Node:
    def __init__(self, prev, value, next_node, key):
        self.value = value
        self.next = next_node
        self.prev = prev
        self.key = key

class LRUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} #int, node 
        self.head = None
        self.tail = None

    def get(self, key: int) -> int:
        if key in self.cache:
            #update LRU list
            curr = self.cache[key]
            if curr is not self.head:
                if curr is self.tail:
                    self.tail = curr.prev 
                    self.tail.next = None
                else:
                    curr.prev.next = curr.next 
                    curr.next.prev = curr.prev 

                curr.prev = None
                curr.next = self.head 
                self.head.prev = curr
                self.head = curr

            return self.cache[key].value
        else:
            return -1
        


    def put(self, key: int, value: int) -> None:
        #update LRU list and cache
        if key in self.cache:
            curr = self.cache[key]
            curr.value = value

            if curr is not self.head:
                if curr is self.tail:
                    self.tail = curr.prev 
                    self.tail.next = None
                else:
                    curr.prev.next = curr.next 
                    curr.next.prev = curr.prev 

                curr.prev = None
                curr.next = self.head 
                self.head.prev = curr
                self.head = curr
        else:
            self.cache[key] = Node(None, value, None, key)
            curr = self.cache[key] 
            curr.next = self.head 
            if self.head:
                self.head.prev = curr
            else:
                self.tail = curr 
            self.head = curr
        
        if len(self.cache) > self.capacity:
            if self.head is self.tail:
                self.head = None
                self.tail = None
            else:
                del self.cache[self.tail.key]
                self.tail.prev.next = None
                self.tail = self.tail.prev
        
        



