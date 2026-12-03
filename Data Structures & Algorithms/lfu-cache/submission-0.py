#if a key is used or updated, move it to the back
#double linked list, need to store front, back, and capacity as well
#front represents LFU, back represents MRU 
#cache for get {} -> key, node

class Node():

    def __init__(self, value, node_next, node_prev, frequency, key):
        self.next = node_next
        self.val = value 
        self.prev = node_prev 
        self.frequency = frequency
        self.key = key

class DoublyLinkedList():
    def __init__(self):
        self.front = None
        self.back = None
    
    # Append to end
    def add(self, node):
        node.next = None
        node.prev = self.back

        if self.back:
            self.back.next = node
            self.back = node
        else:
            self.front = node
            self.back = node

    # Remove any node
    def remove(self, node):
        prev_node = node.prev
        next_node = node.next

        if node is self.front and node is self.back:
            self.front = None
            self.back = None

        elif node is self.front:
            self.front = next_node
            next_node.prev = None

        elif node is self.back:
            self.back = prev_node
            prev_node.next = None

        else:
            prev_node.next = next_node
            next_node.prev = prev_node

        # Completely detach the removed node
        node.prev = None
        node.next = None         

    def isEmpty(self):
        return self.front is None


#logic: each frequency (count) has a doubly linked list so we can keep track of front and back
#freq[1] = Node -> Node -> Node
#freq[2] = Node -> Node
#freq[3] = Node 

class LFUCache:

    def __init__(self, capacity: int):
        self.capacity = capacity
        self.cache = {} #key -> node
        self.freq = {} #freq -> DoubleLinkedList 
        self.min_freq = 1

    def get(self, key: int) -> int:
        if key in self.cache:
            curr = self.cache[key]
            
            #update our current nodes frequency 
            if curr.frequency+1 not in self.freq:
                self.freq[curr.frequency+1] = DoublyLinkedList()

            #always call remove before add 
            self.freq[curr.frequency].remove(curr)
            self.freq[curr.frequency+1].add(curr)

            #update our frequency
            curr.frequency += 1

            #update min_freq
            if self.freq[self.min_freq].isEmpty():
                self.min_freq = curr.frequency

            return self.cache[key].val
        else:
            return -1

    def put(self, key: int, value: int) -> None:
       #use len(self.cache) to get our current size
        if key in self.cache:
            curr = self.cache[key]
            curr.val = value
            curr.key = key 

            if curr.frequency+1 not in self.freq:
                self.freq[curr.frequency+1] = DoublyLinkedList()

            self.freq[curr.frequency].remove(curr)
            self.freq[curr.frequency+1].add(curr)

            curr.frequency += 1

            if self.freq[self.min_freq].isEmpty():
                self.min_freq = curr.frequency

        else:
            #deal with logic when adding, .ie if len(self.cache) > self.capacity
            self.cache[key] = Node(value, None, None, 1,key)
            curr = self.cache[key]

            if curr.frequency not in self.freq:
                self.freq[curr.frequency] = DoublyLinkedList()

            self.freq[curr.frequency].add(curr)

            if len(self.cache) > self.capacity:
                to_delete = self.freq[self.min_freq].front
                self.freq[self.min_freq].remove(to_delete)
                del self.cache[to_delete.key]
                
            self.min_freq = 1
                









# Your LFUCache object will be instantiated and called as such:
# obj = LFUCache(capacity)
# param_1 = obj.get(key)
# obj.put(key,value)