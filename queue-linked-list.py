class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
       
class stack_list:
    def __init__(self):
        self.head = None
    
# push pop top print empty
    def isEmpty(self):
        if self.head is None:
            return True
        else:
            return False
    
    def push(self,ele):
        new_node = Node(ele)
        if self.head is None:
            self.head = new_node
            return
        
        start = self.head
        while start.next is not None:
            start = start.next
        start.next = new_node        
    
    def pop(self):
        if self.isEmpty() == True:
            return -1
        
        if self.head.next is None:
            start = self.head
            self.head = None
            return start.data
        
        start = self.head
        while start.next.next:
            start = start.next
        
        p = start.next
        start.next = None
        return p.data    
             
    
    def top(self):
        return self.head.data
    
    def print_list(self):
        current = self.head
        while current:
            print(current.data, end=" ")
            current = current.next
        print()
                            
l1= stack_list()
while True:
    print("\n1:push\t2:pop\t3:top\t4:Display\t5:Exit\n")

    ch = int(input("Enter choice: "))
    if ch == 1:
        ele = int(input("Enter element push: "))
        l1.push(ele)
        print("\nUpdated stack:")
        l1.print_list() 

    elif ch == 2:
        ele = l1.pop()
        if ele == -1:
            print("queue is a empty")
        else:
            print(f"Element pop from stack: {ele}")
            print("\nUpdated list:")
            l1.print_list()

    elif ch == 3:
        ele = l1.top()
        print(f"Element at the top: {ele}")

    
    elif ch == 4:
        print("The queue is:")
        l1.print_list()
    
    elif ch == 5:
        print("THANK YOU")
        break        
    else:
        print("Invalid choice")
                                