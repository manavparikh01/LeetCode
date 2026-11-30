# Definition for singly-linked list.
# class ListNode:
#     def __init__(self, val=0, next=None):
#         self.val = val
#         self.next = next
class Solution:
    def mergeKLists(self, lists: list[ListNode | None]) -> ListNode | None:
        if not lists or len(lists) == 0:
            return None
        while len(lists) > 1:
            res = []
            for i in range(0, len(lists), 2):
                list1 = lists[i]
                list2 = lists[i + 1] if i + 1 < len(lists) else None
                tlist = self.mergeList(list1, list2)
                res.append(tlist)
            lists = res
        return lists[0]

    def mergeList(self, a: ListNode | None, b: ListNode | None):
        head = curr = ListNode(0)
        while a and b:
            if a.val <= b.val:
                curr.next = a
                a = a.next
            else:
                curr.next = b
                b = b.next
            curr = curr.next
        if a:
            curr.next = a
        else:
            curr.next = b
        return head.next