# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next

class Solution:
    def reverseList(self, head: Optional[ListNode]) -> Optional[ListNode]:
        stack = []
        if head is None:
            return head
        iterative = head
        while iterative.next is not None:
            stack.append(iterative.val)
            iterative = iterative.next

        stack.append(iterative.val)
        

        newList = ListNode(0, None)
        newListHead = newList 
        for i in range(0,len(stack)):
            item = stack.pop()
            newListHead.next = ListNode(item, None)
            newListHead = newListHead.next

        return newList.next
