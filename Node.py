class Node:
    def __init__(self, val):
        self._val = val
        self.left = None
        self.right = None
    def insert(self, val):
        if self._val > val:
            if self.left == None:
                self.left = Node(val)
            else:
                self.left.insert(val)
        elif(self._val < val):
            if self.right == None:
                self.right = Node(val)
            else:
                self.right.insert(val)
    def find(self, val):
        if self._val == val:
            return True
        elif (self._val > val) and (self.left != None):
            return self.left.find(val)
        elif (self._val < val) and (self.right != None):
            return self.right.find(val)
        return False