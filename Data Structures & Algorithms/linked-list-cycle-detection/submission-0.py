# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, x):
#         self.val = x
#         self.next = None

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        #take a dummy node and initialize a slow and a fast pointers according to floyd algo
        dummy = ListNode()
        dummy.next = head
        slow = fast = dummy
        while fast and fast.next:
            # for every single node moved by slow pointer fast pointer will move 2 nodes, and if there is a cycle they are eventually going to get equal and exit the loop, if not the fast.next should equal to none and return False
            fast = fast.next.next
            slow = slow.next
            if slow is fast:
                return True
        return False