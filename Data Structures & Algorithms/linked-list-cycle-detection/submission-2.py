# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:
        visited = []
        # visited.append(head.val)
        # head = head.next
        if head == None:
            return False
        while head:
            if head in visited:
                return True
            else:
                visited.append(head)
                head = head.next
        return False
        