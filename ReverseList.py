class ListNode:
    def __init__(self, val: int, next: "ListNode" = None):
        self.val = val
        self.next = next


class LinkedList:
    def __init__(self, head: "ListNode") -> None:
        self.head = head


    def display(self):
        temp = self.head

        while temp:

            print(temp.val, end=" -> ")

            temp = temp.next

    def rev(self, head: "ListNode") -> "ListNode":

        if not head or not head.next:
            return head

        new_head = self.rev(head.next)

        head.next.next = head
        head.next = None

        return new_head


node3 = ListNode(3)
node2 = ListNode(2, node3)
node1 = ListNode(1, node2)

linkedlist = LinkedList(node1)
linkedlist.rev(node1)
linkedlist.display()

