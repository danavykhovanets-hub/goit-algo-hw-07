#Building a tree from textbook example

class Node:
    def __init__(self, key):
        self.left = None
        self.right = None
        self.val = key


def insert(root, key):
    if root is None:
        return Node(key)
    
    if key < root.val:
        root.left = insert(root.left, key)
    else:
        root.right = insert(root.right, key)
    
    return root

root = Node(5)
root = insert(root, 3)
root = insert(root, 2)
root = insert(root, 4)
root = insert(root, 7)
root = insert(root, 6)
root = insert(root, 8)

#Task_1
def search_max_value(root):
    if root is None:
        return None
    
    current = root
    while current.right is not None:
        current = current.right
    
    return current.val

#Task_2

def search_min_value(root):
    if root is None:
        return None
    
    current = root
    while current.left is not None:
        current = current.left
    
    return current.val


#Task_3
def sum_value(root):
    if root is None:
        return 0
    
    return root.val + sum_value(root.left) + sum_value(root.right)

#Results Tasks 1 to 3

print("Max value:", search_max_value(root))
print("Min value:", search_min_value(root))  
print("Sum:", sum_value(root))                


