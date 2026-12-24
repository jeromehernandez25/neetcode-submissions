# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def mergeTwoLists(self, list1: Optional[ListNode], list2: Optional[ListNode]) -> Optional[ListNode]:
        # Initialize ans to hold sorted list and tail to point to its last node so far
        ans = ListNode()
        tail = ans

        # Initialize nodes to iterate through and compare values from each list
        curr1 = list1
        curr2 = list2

        # Get the value from each list, appending the smaller node to tail
        # Iterate until either list has been exhausted
        while curr1 and curr2:
            l1 = curr1.val
            l2 = curr2.val

            if l1 < l2:
                tail.next = curr1
                curr1 = curr1.next
            else:
                tail.next = curr2
                curr2 = curr2.next
            
            tail = tail.next
        
        # Append the remaining list to tail
        if curr1:
            tail.next = curr1
        else:
            tail.next = curr2
        
        # Return the node after the dummy node of ans
        return ans.next
