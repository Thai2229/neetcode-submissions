class Node:
    def __init__(self, next_node, value):
        self.next = next_node
        self.val = value 

class MyCircularQueue:

    def __init__(self, k: int):
        self.capacity = k
        self.curr_size = 0
        self.front = None
        self.rear = None

    def enQueue(self, value: int) -> bool:
        if self.curr_size == 0:
            self.front = Node(None, value)
            self.rear = self.front
            self.curr_size += 1
            return True 

        elif self.curr_size < self.capacity:
            self.rear.next = Node(None, value)
            self.rear = self.rear.next
            self.curr_size += 1

            return True

        else:
            return False 

    def deQueue(self) -> bool:
        if self.curr_size >= 2:
            self.curr_size -= 1
            self.front = self.front.next 
            return True
        
        elif self.curr_size == 1:
            self.front = None
            self.rear = None
            self.curr_size -= 1
            return True 

        else:
            return False


    def Front(self) -> int:
        if self.front:
            return self.front.val
        return -1

    def Rear(self) -> int:
        if self.rear:
            return self.rear.val 
        return -1

    def isEmpty(self) -> bool:
        if self.front:
            return False
        return True 

    def isFull(self) -> bool:
        if self.curr_size == self.capacity:
            return True
        return False 


# Your MyCircularQueue object will be instantiated and called as such:
# obj = MyCircularQueue(k)
# param_1 = obj.enQueue(value)
# param_2 = obj.deQueue()
# param_3 = obj.Front()
# param_4 = obj.Rear()
# param_5 = obj.isEmpty()
# param_6 = obj.isFull()