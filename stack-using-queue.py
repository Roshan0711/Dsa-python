class stack:
    def __init__(self):
        self.q1 = deque()
        self.q2 = deque()
    
    def push(self,data):
        self.q2.append(data)
        while(self.q1):
            self.q2.append(self.q1.popleft())
        self.q1 , self.q2 = self.q2 , self.q1
    
    def pop(self):
        if self.q1:
            self.q1.popleft()
    
    
    def top(self):
        if self.q1:
            return self.q1[0]  
        else:
            return None
    
    def isEmpty():
        if len(self.q1) == 0:
            return True
        else:
            return False
                  
                    