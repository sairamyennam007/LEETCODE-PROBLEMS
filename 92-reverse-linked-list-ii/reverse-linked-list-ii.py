# Definition for singly-linked list.
# class ListNode(object):
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution(object):
    def reverseBetween(self, head, left, right):
        """
        :type head: Optional[ListNode]
        :type left: int
        :type right: int
        :rtype: Optional[ListNode]
        """
        if left==right:
            return head
        left1=head
        right1=head
        prev1=None
        while left>1:
            prev1=left1
            left1=left1.next
            left-=1
        while right!=1:
            right1=right1.next
            right-=1
        prev2=right1.next
        curr=left1.next
        prev=left1
        while curr!=prev2:
           temp=curr.next
           curr.next=prev
           prev=curr
           curr=temp
        if prev1:
          prev1.next=right1
        else:
            head=right1
        left1.next=prev2
        return head