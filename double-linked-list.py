class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class double_linked_list:
    def __init__(self):
        self.head = None
        
    def insertAtStart(self,ele):
        new_node = Node(ele)
        new_node.next = self.head
        new_node.prev = None

        if self.head is not None:
            self.prev = new_node
        
        self.head = new_node
    
    def insertAtLast(self,ele):
        new_node = Node(ele)
        if self.head is None:
            new_node.prev = None
            new_node.next = self.head
            self.head = new_node
            return
                    
        start = self.head
        while start.next is not None:
            start = start.next
            
        start.next = new_node
        new_node.prev = start
        new_node.next = None
        
    def insertAtGivenPos(self,pos,ele):
        if pos > self.getCountOfLinkedList()+1:
            print("wrong pos given")
            return
        
        new_node = Node(ele)
        
        if pos == 1:
            new_node.next = self.head
            self.prev = new_node
            self.head = new_node
            new_node.prev = None
            return
        
        if pos == self.getCountOfLinkedList()+1:
            self.insertAtLast(ele)
            return
            
        start = self.head
        for i in range(1, pos - 1):
            start = start.next
        p = start.next    
        new_node.next = start.next
        p.prev = new_node                
        new_node.prev = start
        start.next = new_node
        
    def insertAfterGivenNode(self,ele,data): 
        if self.searchInlinkedList(ele) != True:
            print("given element not found")   
            return
        
        new_node = Node(data)
        start = self.head
        
        while(start):
            if start.data == ele:
                p = start.next 
                if p is not None:
                    p.prev = new_node
                new_node.next = p
                new_node.prev = start
                start.next = new_node
                break
            start = start.next
    
    def deleteBeginning(self):
        if self.head is None:
            return -1            
        
        start =self.head
        if start.next:
            p = start.next
            self.head = p
            p.prev = None
        else:
            self.head = None
        return start.data
    
    def deleteEnd(self):
        if self.head is None:
            return -1
        
        if self.head.next is None:
            start = self.head
            self.head = None
            return start.data
        
        start = self.head
        while(start.next.next):
            start = start.next
        
        if start.next:
            p = start.next
            start.next = None
        else:
            self.head = None   
        return p.data
    
    def deleteElement(self, data):
        if self.head is None:
            print("Doubly linked list is empty.")
            return
       
        if self.head.data == data:
            deleted_node = self.head
            self.head = self.head.next
            if self.head:
                self.head.prev = None
            deleted_node.next = None
            return deleted_node.data
        
        start = self.head
        while start.next is not None:
            if start.next.data == data:
                break
            else:
                start = start.next

        if start.next is None:
            return -2

        if start.next.next is not None:
            p = start.next
            start.next = p.next
            p.next.prev = start
        else:
            p = start.next
            start.next = None
            p.prev = None

        return p.data
    
    
    def deletePos(self , pos):
        if self.head is None:
            return -1
              
        if pos == 1:
            return self.deleteBeginning()
        
        if pos == self.getCountOfLinkedList():
            return self.deleteEnd()
        
        if pos > self.getCountOfLinkedList():
            print("invalid position")
            return 0
        
        
        start = self.head
        for i in range(1, pos - 1):
            start = start.next     
        p = start.next
        start.next = p.next
        p.next.prev = start 
        return p.data
                                                  
    
    # search , count , sort , reverse , Print

    def getCountOfLinkedList(self):
        start = self.head
        count = 0
        while(start):
            start = start.next
            count +=1
        return count
    
    def searchInlinkedList(self,data):
        start = self.head
        while(start is not None):
            if start.data == data:
                return True
            else:
                start = start.next
        return False        
            
    def sortLinkedList(self):
        start = self.head
        if start is None:
            return
        
        for i in range(self.getCountOfLinkedList()-1):
            start = self.head            
            for j in range(self.getCountOfLinkedList()-i-1):
                if start.data > start.next.data:
                    start.data, start.next.data = start.next.data ,start.data
                start = start.next
                
    def reverse(self):
        prev = None
        start = self.head
        while(start is not None):
            next_node = start.next
            start.next = prev
            prev = start
            start = next_node
        self.head =     prev    
                                       
        
    def print_list(self):
        start = self.head
        while start:
            print(start.data, end=" ")
            start = start.next
        print() 
        
    
    def removeDuplicate(self):
        if self.head is None:
            return
        
        start = self.head
        while(start):
            temp = start
            while(temp.next):
                if temp.next.data == start.data:
                    temp.next = temp.next.next
                    if temp.next is not None:
                        temp.next.prev = temp
                else:
                    temp = temp.next
            start = start.next
    
    def rotateLL(self,pos):
        if pos > self.getCountOfLinkedList():
            return
        start = self.head
        for i in range(1,pos):
            start = start.next
            
        k = start.next.next   
        while(k.next):
            k = k.next
        
        k.next = self.head
        self.head.prev = k
        self.head = start.next
        start.next.prev = None 
        start.next = None 
        
    def rotateLLL(self,pos):
        if pos > self.getCountOfLinkedList():
            return
        
        length = 1
        start = self.head
        
        while start:
            start = start.next
            length +=1
        
        pos = pos % length
        
        if pos == 0:
            return
        
        start = self.head
        for _ in range(length - pos):
            start = start.next
        
        start.prev.next = None
        start.prev = None
        start.next =self.head
        self.head.prev = start
        self.head = start                       
    
l1 = double_linked_list()
while True:
    print("\n1:InsertBeginning\t2:InsertEnd\t3:InsertPosition\t4:insertAtGivenPos"
          "5:DeleteBeginning\t6:DeleteEnd\n7:DeletePosition\t"
          "8:DeleteElement\t9:Search\t10:count\t11:Sort\t12:Reverse\n"
          "13:Display\t14:removeDuplicate\t15:rotateLLtoLeft\t16:rotateLLtoRight\t17:Exit\n")

    ch = int(input("Enter choice: "))
    if ch == 1:
        ele = int(input("Enter element to insert at Beginning: "))
        l1.insertAtStart(ele)
        print("\nUpdated list:")
        l1.print_list()

    elif ch == 2:
        ele = int(input("Enter element to insert at End: "))
        l1.insertAtLast(ele)
        print("\nUpdated list:")
        l1.print_list()

    elif ch == 3:
        ele = int(input("Enter element to insert: "))
        pos = int(input("Enter position: "))
        l1.insertAtGivenPos(pos,ele)
        print("\nUpdated list:")
        l1.print_list()
        
    elif ch == 4:
        ele = int(input("Enter that element to insert after : "))
        data = int(input("Enter new element : "))
        l1.insertAfterGivenNode(ele , data)
        print("The linked list is:")
        l1.print_list()    

    elif ch == 5:
        ele = l1.deleteBeginning()
        if ele == -1:
            print("Linked List is empty")
        else:
            print(f"Element deleted from beginning: {ele}")
        print("\nUpdated list:")
        l1.print_list()

    elif ch == 6:
        ele = l1.deleteEnd()
        if ele == -1:
            print("Linked List is empty")
        else:
            print(f"Element deleted from End: {ele}")
        print("\nUpdated list:")
        l1.print_list()

    elif ch == 7:
        pos = int(input("Enter position to delete the element: "))
        ele = l1.deletePos(pos)
        if ele == -1:
            print("Linked List is empty")
        elif ele != -1 and ele != 0:
            print(f"Element deleted from position {pos}: {ele}")
        print("\nUpdated list:")
        l1.print_list()

    elif ch == 8:
        ele = int(input("Enter element to delete: "))
        ele1 = l1.deleteElement(ele)
        if ele1 == -1:
            print("list is empty")
        elif l1.getCountOfLinkedList() == 0 :
            print(f"after deleting {ele1} list become empty")  
        elif ele1 == -2:
            print("data not found in linked list")              
        else:    
            print("\nUpdated list:")
            l1.print_list()

    elif ch == 9:
        ele = int(input("Enter element to search: "))
        if l1.searchInlinkedList(ele):
            print(f"{ele} is present in the list")
        else:
            print(f"{ele} is not present in the list")

    elif ch == 10:
        print(f"Total number of nodes: {l1.getCountOfLinkedList()}")

    elif ch == 11:
        l1.sortLinkedList()
        print("Sorted list is:")
        l1.print_list()

    elif ch == 12:
        l1.reverse()
        print("Reversed list is:")
        l1.print_list()

    elif ch == 13:
        print("The linked list is:")
        l1.print_list()
    
    elif ch == 14:
        l1.removeDuplicate()
        print("The linked list is:")
        l1.print_list()
    
    elif ch == 15:
        ele = int(input("Enter a Number to rotate: "))
        l1.rotateLL(ele)
        print("The linked list is:")
        l1.print_list()       
    
    elif ch == 16:
        ele = int(input("Enter a Number to rotate: "))
        l1.rotateLLL(ele)
        print("The linked list is:")
        l1.print_list()      
    
    elif ch == 17:
        print("THANK YOU")
        break            
    else:
        print("Invalid choice")
                