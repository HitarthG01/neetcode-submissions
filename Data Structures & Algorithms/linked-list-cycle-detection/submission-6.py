# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next


class Solution:
    def hasCycle(self, head: Optional[ListNode]) -> bool:

        curr = head
        the_set = set()

        if curr is not None:
            the_set.add(curr)
        else:
            return False

        while curr.next not in the_set:
            curr = curr.next
            the_set.add(curr)
            if curr is None:
                return False
        return True
