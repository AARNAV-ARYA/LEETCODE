# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:


        dummynode = ListNode()
        curr = dummynode

        heap = []

        #enter the first 0 index element into the heap
        for i , node in enumerate(lists):
            if node:
                heapq.heappush(heap , (node.val , i , node))

        #heapify 
        while heap: 
            val , i , node = heapq.heappop(heap)

            curr.next = node
            curr = curr.next

            if node.next: #add more elements to the heap to heapify 
                heapq.heappush(heap , (node.next.val , i , node.next))

        return dummynode.next





