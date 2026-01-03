#to do rotations on this tree 

class Node:
    def __init__(self,value):
        self.value=value
        self.left=None
        self.right=None
        self.height=1

def show_tree(root):
    print("(",end="",flush=True)
    if (root.left!=None):
        show_tree(root.left)
    print(root.value,end="",flush=True)
    if(root.right!=None):
        show_tree(root.right)
    print(")",end="",flush=True)

def createLeftSkewed(n): 
    for i in range(n):
        if (i==0):
            a=Node(n)
            b=a
        else :
            b.left=Node(n-i)
            b=b.left
    return a    

def options(node):
    ops = []
    if node.right:
        ops.append(1)
    if node.left:
        ops.append(2)

    if ops:
        print("Allowed rotations:", ops)
    else:
        print("No rotations possible")
    return ops


def rotate_left(node,parent):
    t2=node.right
    node.right=t2.left
    t2.left=node
    if parent:
        if(parent.left==node):
            parent.left=t2
        elif(parent.right==node):
            parent.right=t2 
    return t2

       
def rotate_right(node,parent):
    t2=node.left
    node.left=t2.right
    t2.right=node
    if parent:
        if(parent.left==node):
            parent.left=t2
        elif(parent.right==node):
            parent.right=t2
    return t2

def searchNode(root,el,parent):
    if(root==None):
        return None
    if(root.value==el):
        return [root,parent]
    elif(root.value<el):
        return searchNode(root.right,el,root)
    else:
        return searchNode(root.left,el,root)




n=int(input("Enter the number of trees to be inputed"))
root =  createLeftSkewed(n)
show_tree(root)
while(1):
    el=int(input("Enter the node to be rotated "))
    ls=searchNode(root,el,None)
    if(ls==None):
        print("No such node found")
        continue
    no=ls[0]
    parent=ls[1]
    op=options(no)
    if(len(op)==0):
        continue
    else :
        side =int(input("enter the side to rotate (1- left ,2-right)"))
        if side not in op:
            continue
        if (side==1):
           new= rotate_left(no,parent)
        elif(side==2):
           new= rotate_right(no,parent)
        if parent is None:
            root=new
    show_tree(root)
    print("Hello")
show_tree(root)
