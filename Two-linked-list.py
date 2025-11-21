class Node:
    def __init__(self, data=0 , next=None):
        self.data = data
        self.next = next


def add2List(l1,l2):
    temp = l1
    while temp.next:
        temp = temp.next
    
    temp.next = l2    
    return l1
    
def print_list(l1):
        current = l1
        while current:
            print(current.data, end=" ")
            current = current.next
        print()
                
def addLeetCode(l1,l2): 
    sum = 0
    node = Node()
    duplicate_node = node
    while l1 != None or l2 != None or sum != 0:
        if l1 is not None:
            sum +=l1.data
            l1 = l1.next
        if l2 is not None:
            sum +=l2.data
            l2 = l2.next   
        new_node = Node()
        new_node.data =  sum%10
        duplicate_node.next = new_node   
        duplicate_node = new_node

        sum = int(sum/10)
    return node.next           
           
     
def reverse(l1):
    prev = None
    start = l1 
    while start:
        new_node = start.next
        start.next = prev
        prev = start
        start = new_node    
    return prev 

def reversedLeetCode(l1):
    prev = None
    start = l1 
    dummy = deepcopy(l1) 
    count = 0
    while start:
        new_node = start.next
        start.next = prev
        prev = start
        start = new_node 
        count +=1   
    s=0
    for i in range(count//2):
        s = max(s, l1.data+prev.data)
        dummy = dummy.next
        prev = prev.next
    return s

def reverseFromIndex(head , left, right):
    start = head
    copy = Node(0,head)
    prev = copy
    for i in range(left-1):
        prev = prev.next
    start = prev.next
    for i in range(right-left):
        new_node = start.next
        start.next = new_node.next
        new_node.next = prev.next
        prev.next = new_node
    return copy.next

def middleNode(head): 
    start = head
    dummy = head
    prev = dummy
    count = 1
    while start.next:
        count +=1
        start = start.next
    if count%2 != 0:
        for i in range ((count//2)-1):
            dummy = dummy.next
        
        if dummy.next:
            dummy.next = dummy.next.next    
        return prev
    else:
        for i in range ((count//2)-1):
            dummy = dummy.next
        if dummy.next:    
            dummy.next = dummy.next.next    
        return prev    
    
def sortLinkedList(l1,l2):
    temp = l1
    
    while temp.next:
        temp = temp.next
    temp.next = l2 
    start = l1
    print_list(start)
    count = 0
    
    while start.next:
        start = start.next
        count +=1
    for i in range(count):
        start = l1
        for j in range(count-i-1):
            if start.data > start.next.data:
                start.data , start.next.data =  start.next.data , start.data
            start = start.next
    return l1                    
            
 
def removeElement(head , n):
        temp = head
        count = 0
        while temp:
            count +=1
            temp = temp.next
        
        print(count)
        if count == 1:
            return None    

        temp = head    
        for i in range(count-n-1):
            temp = temp.next
        if temp.next:    
            temp.next = temp.next.next 
        else:
            temp.next = None     
        return head  

def removeDuplicate(head):
    start = head
    while(start):
        temp = start 
        while(temp.next):
            if (temp.next.data == start.data):
                temp.next = temp.next.next
            else:
                temp = temp.next
        start = start.next
    return head            

def reorderList(head):
    if not head or not head.next:
        return
            
    prev = None  
    slow, fast = head, head
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    
    print_list(slow)    
    print_list(fast)    

    start = slow    

    while start:
        new_node = start.next
        start.next = prev
        prev = start
        start = new_node

    first_half = head
    second_half = prev
    while second_half.next:
        temp1 = first_half.next
        temp2 = second_half.next
            
        first_half.next =second_half
        second_half.next = temp1
            
        first_half =temp1
        second_half = temp2
    print_list(head)    
                
     
def removeElements(head, val):
    if head is None:
        return None
    
    dummy = Node(0)
    dummy.next = head    
    temp = head
    print_list(dummy)
    while temp.next:
        if temp.next.data == val:
            temp.next = temp.next.next
        else:
            temp = temp.next
    return dummy.next                
    
                                
destination_list = Node(7)
destination_list.next = Node(7)
destination_list.next.next = Node(7)
destination_list.next.next.next = Node(7)
# destination_list.next.next.next.next = Node(4)
# destination_list.next.next.next.next.next = Node(6)

source_list = Node(9)
source_list.next = Node(2)
source_list.next.next = Node(7)


l1 = removeElements(destination_list,7)
print_list(l1)  

# print_list(destination_list)
# l1 = reverseFromIndex(destination_list,2,4)
# l1  = reorderList(destination_list)
# print_list(l1)


