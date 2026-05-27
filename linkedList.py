class Node:
    def __init__(self, val = 0, next = None):
        self.val = val 
        self.next = next

dummy = Node(0)
curr = dummy

curr.next = Node(1)
curr.next.next = Node(2)

print("curr", curr.next.next.val)
print("dummy", dummy.next.next.val)

    