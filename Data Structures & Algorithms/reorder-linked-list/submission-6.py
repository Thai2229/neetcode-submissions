# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reorderList(self, head: Optional[ListNode]) -> None:
        #two pointers, one for 0 -> n-1 and one for n-1 -> 0
        #get first half and make end point to none, reverse second half, then combine


        #first half
        

        #0, 1, 2, 3 -> 0, 3, 1, 2 good
        #0, 1, 2, 3, 4 -> 0, 4, 1, 3, 2 good 


        #reversed second half
        prev = None
        reverse = head
        fast = reverse

        while fast:
            prev = reverse 
            reverse = reverse.next
            if fast.next:
                fast = fast.next.next 
            else:
                fast = fast.next
        
        prev.next = None 

         #[0, 1, 2, 3, 4, 5, 6] 3-> None and reverse = 4 

        prev = None #reset prev to use again 
        while reverse:
            temp = reverse.next
            reverse.next = prev
            prev = reverse
            reverse = temp 

        #prev now stores beginning of reversed list 
        reverse = prev 
        curr = head

        #[0,1,2,3]
        #[6,5,4]

        #[2,4,6,8,10] ->
        #[2,4,6]
        #[10,8]

        #[2,10,4,8,6]
        while reverse:
            temp = curr.next
            curr.next = reverse 
            curr = temp
            
            temp = reverse.next
            reverse.next = curr
            reverse = temp
