class node:
    def __init__(self,val,next=None):
        self.val = val 
        self.next = next
    @staticmethod
    def run(head):
        current = head 
        while current:
            print(current.val)
            current = current.next
    @staticmethod
    def add(head):
        value = 0
        current = head 
        while current :
            value+= current.val
            current = current.next
        print(value)
    @staticmethod
    def reverse(head):
        prev = None
        current = head 
        while current:
            new_node = current.next
            current.next = prev
            prev = current 
            current = new_node 
        return prev 
            
s1 = node(3)
s1.next = node(4)
s1.next.next =node(5)
node.run(s1)
node.add(s1)
reverse_head = node.reverse(s1)
node.run(reverse_head)
