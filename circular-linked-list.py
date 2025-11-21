class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class circular_linked_list:
    def __init__(self):
        self.head = None   
    
    def insertAtStart(self,ele):
        new_node = Node(ele)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            start = self.head
            while start.next!= self.head:
                start = start.next
            start.next = new_node
            new_node.next = self.head
            self.head = new_node
    
    def insertAtLast(self,ele):
        new_node = Node(ele)
        if self.head is None:
            self.head = new_node
            new_node.next = self.head
        else:
            start = self.head
            while start.next != self.head:
                start = start.next
            start.next = new_node
            new_node.next = self.head
            
    
    def insertAtGivenPos(self,pos,data):
        if pos > self.getCountOfLinkedList()+1:
            print("wrong pos given")
            return
        
        new_node = Node(data)
        if pos == 1:
            self.insertAtStart(data)
            return
        
        if pos == self.getCountOfLinkedList() +1:
            self.insertAtLast(data)
        
        
        start = self.head
        for i in range(1, pos - 1):
            start = start.next
        new_node.next = start.next
        start.next = new_node
        
    def insertAfterGivenNode(self,ele,data):
        if self.searchInlinkedList(ele) != True:
            print("given element not found")   
            return
        
        new_node = Node(data)
        start = self.head
        while(start):
            if start.data == ele and start.next != self.head:
                new_node.next = start.next
                start.next = new_node
                
            elif  start.next == self.head:
                new_node.next  = self.head
                start.next = new_node 
                break
            start = start.next    
                            
    def deleteBeginning(self):
        if self.head is None:
            return -1
        start = self.head
        p = self.head
        if start.next == self.head:
            start.next = None
            self.head = None
            return p.data
        else:
            while(start.next != self.head):
                start = start.next
        
            self.head = p.next    
            start.next = self.head
            return p.data
        
    def deleteEnd(self):
        if self.head is None:
            return -1
            
        start = self.head
        p = self.head
        if start.next == self.head:
            start.next = None
            self.head = None
            return p.data
            
        while(start.next.next != self.head):
            start = start.next
        p = start.next
        start.next = self.head
        return p.data            
            
    def deletePos(self,pos):
        if self.head is None:
            return -1   
        
        if pos > self.getCountOfLinkedList():
            print("position not correct")
            return
        
        if pos == 1:
            return self.deleteBeginning()
        
        if pos == self.getCountOfLinkedList():
            return self.deleteEnd()
        
        start = self.head
        for i in range(1, pos - 1):
            start = start.next
        
        p = start.next
        start.next = start.next.next
        return p.data    
    
    def deleteElement(self,ele):
        if self.head is None:
            return -1   
        
        if self.searchInlinkedList(ele) == False:
            return -2
        
        start = self.head
        if (start.data == ele):
            return self.deleteBeginning()
        
        while(start.next != self.head):
            if(start.next.data == ele):
                break
            else:
                start = start.next
                
        if(start.next != self.head):
            p = start.next
            start.next = start.next.next
            return p.data
        else:  
            return self.deleteEnd()  
        
    def deleteMiddle(self):
        if self.head is None:
            return -1
        
        p = self.getCountOfLinkedList()
        p = p%2
        self.deletePos(p)
                         
# search , count , sort , reverse , Print

    def getCountOfLinkedList(self):
        start = self.head
        count = 0
        while(start):
            start = start.next
            count +=1
            if start.next == self.head:
                count +=1
                break    
        return count
    
    def searchInlinkedList(self,data):
        if not self.head:
            return False

        start = self.head
        while True:
            if start.data == data:
                return True
            start = start.next
            if start == self.head:
                break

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
        while True:
            next_node = start.next
            start.next = prev
            prev = start
            start = next_node
            if start == self.head:
                break
        self.head.next = prev    
        self.head = prev    
                                       
        
    def print_list(self):
        if self.head is None:
            print("Circular linked list is empty.")
            return
        
        start = self.head
        while True:
            print(start.data, end=" ")
            start = start.next
            if start == self.head:
                break
            if start.next == self.head:
                print(start.data, end=" ")  # print the last element
                break
        print() 
    
    def removeDuplicate(self):   
        start = self.head
        while(start.next != self.head):
            temp = start
            while(temp.next != self.head):
                if (temp.next.data == start.data):
                    temp.next = temp.next.next
                else:    
                    temp = temp.next
            start = start.next
    
    def rotateLL(self,pos):    
        if pos > self.getCountOfLinkedList():
            return
        
        start = self.head
        
        for i in range(1,pos):
            start = start.next
            
        self.head = start.next    
        start.next = self.head        
        
            
    def rotateLLL(self,pos):
        if pos > self.getCountOfLinkedList():
            return 
        
        length = 1
        start = self.head
        
        while start.next != self.head:
            start = start.next
            length +=1
        
        pos = pos % length
        
        if pos == 0:
            return
        
        start = self.head
        for _ in range(length - pos - 1):
            start = start.next
        
        new_head = start.next 
        start.next = new_head
        start = new_head
        
        while start.next != self.head:
            start = start.next
            
        start.next = self.head
        self.head = new_head                                
                                
l1 = circular_linked_list()

while True:
    print("\n1:InsertBeginning\t2:InsertEnd\t3:InsertPosition\t4:insertAtGivenPos\n"
          "5:DeleteBeginning\t6:DeleteEnd\n7:DeletePosition\t8:DeleteElement"
          "\t9:Search\t10:count\t11:Sort\t12:Reverse\n"
          "13:Display\t14:removeDuplicate\t15:rotateLLtoLeft\t16:rotateLLtoRight\t17:Exit")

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
                