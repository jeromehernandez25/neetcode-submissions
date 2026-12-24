# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        # Traverse the linked list while reversing pointers in place
        # Need to save previous and current nodes to reverse pointers
        # Before reversing, save a reference to the next node to track remaining list
        # When current node holds None, end of list reached, and the node
        # at prev is the head of the reversed linked list.
        prev, curr = None, head

        while curr:
            nxt = curr.next
            curr.next = prev
            prev = curr 
            curr = nxt

        return prev