from typing import Optional

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution:
    def addTwoNumbers(self, l1: Optional[ListNode], l2: Optional[ListNode]) -> Optional[ListNode]:
        dummy = ListNode(0)  # Sentinel node to simplify edge cases
        curr  = dummy
        carry = 0

        while l1 or l2 or carry:
            val1 = l1.val if l1 else 0  # Use 0 if list is exhausted
            val2 = l2.val if l2 else 0

            total     = val1 + val2 + carry
            carry     = total // 10         # Extract carry
            curr.next = ListNode(total % 10) # Store current digit

            curr = curr.next
            if l1: l1 = l1.next
            if l2: l2 = l2.next

        return dummy.next  # Skip sentinel, return actual head


# ── Helper: build linked list from plain list ──────────────
def build(lst):
    dummy = ListNode(0)
    curr  = dummy
    for val in lst:
        curr.next = ListNode(val)
        curr = curr.next  
    print(dummy.next, "dummy here")    
    return dummy.next

# ── Helper: convert result back to list for printing ───────
def to_list(node):
    result = []
    while node:
        result.append(node.val)
        node = node.next
    return result

# ── Test ───────────────────────────────────────────────────
s = Solution()

l1 = build([2, 5, 6])   # Represents 652
l2 = build([6, 7, 8])   # Represents 876

result = s.addTwoNumbers(l1, l2)
print(to_list(result))  # Output: [8, 2, 5, 1]  → represents 1528