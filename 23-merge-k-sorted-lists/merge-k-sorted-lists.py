# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:

        # [1,4,5] [1,3,4] [2,6]
        # build a min heap for each of the k linked lists 
        # each item of the heap will be a listnode 
        # initialize a dummy List Node ? (can i remove it later)
        # while any of the lists still not empty? 
        #       take the min from the top of each heap 
        #            append that to the dummy node 
        
        heap = []
        tie_breaker = 0 

        for head in lists: 
            if head: 
                heapq.heappush(heap, (head.val, tie_breaker, head))
                tie_breaker += 1 

        # pushed all of the smallest elements into the heap 
        dummy = ListNode()
        curr = dummy 

        # while heap still not empty 
        while heap: 
            # pop the next smallest out of the heap 
            _, _, node = heapq.heappop(heap)
            curr.next = node 
            curr = curr.next 

            # push it to the heap 
            if node.next: 
                heapq.heappush(heap, (node.next.val, tie_breaker, node.next))
                tie_breaker += 1 

        return dummy.next 

        


        