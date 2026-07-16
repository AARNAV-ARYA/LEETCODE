# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def reverseKGroup(self, head: Optional[ListNode], k: int) -> Optional[ListNode]:
        temp = head
        count =0 

        while count < k:
            if temp == None:
                return head
            temp= temp.next
            count += 1

        prev = self.reverseKGroup(temp, k)

        #reset again beacuse upwards the temp has reached ahead to check the size of LL
        temp = head
        count = 0 
        while count < k:
            nxt = temp.next
            temp.next = prev
            prev = temp
            temp = nxt
            count += 1

        return prev