class Node:
    def __init__(self,value):
        self.value=value
        self.left=None
        self.right=None
        self.height=1


def encode(root):
    if not root:
        return ""
    return "(" + encode(root.left) + str(root.value) + encode(root.right) + ")"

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


def deep_copy_tree(root):
    # Base case: if the node is null, return null
    if not root:
        return None
    # Create a NEW node with the same value
    new_node = Node(root.value)
    # Recursively copy the left subtree and assign it to the new node's left
    new_node.left = deep_copy_tree(root.left)
    # Recursively copy the right subtree and assign it to the new node's right
    new_node.right = deep_copy_tree(root.right)
    # Return the new node (which is the root of the new deep-copied subtree)
    return new_node


seen=set()
n=int(input("enter the number of nodes "))

edges=set()
unvisited=[createLeftSkewed(n)]

#seen.add(encode(unvisited[0]))
output=[]
while(len(unvisited)!=0):
    
    el=unvisited.pop(0)
    code=encode(el)
    if code in seen:
        continue
    seen.add(code)
    for i in range(1,n+1):
        found=searchNode(el,i,None)
        if not found:
            continue
        node,parent=found
        
        a=deep_copy_tree(el)
        if  node.right:
            a=deep_copy_tree(el)
            node2,parent2=searchNode(a,i,None)
            new=rotate_left(node2,parent2)
            newroot=a
            if (parent2 is None):
                newroot=new
            c2=encode(newroot)
            edges.add((code,c2))
            if c2 not in seen:
                unvisited.append(new)
        if node.left:
            a=deep_copy_tree(el)
            node2,parent2=searchNode(a,i,None) 
            new=rotate_right(node2,parent2) 
            newroot=a           
            if (parent2 is None):
                newroot=new
            c2=encode(newroot)
            edges.add((code,c2))
            if c2 not in seen:
                unvisited.append(newroot)

        new=[] 

edges=list(edges)
print("Edges  of above graph are:")
for edge in edges:
    print(f"{edge[0]} -- {edge[1]}")





def build_rotation_graph(n):
    seen=set()
    edges=set()
    unvisited=[createLeftSkewed(n)]

    while(len(unvisited)!=0):
        el=unvisited.pop(0)
        code=encode(el)
        if code in seen:
            continue
        seen.add(code)

        for i in range(1,n+1):
            found=searchNode(el,i,None)
            if not found:
                continue
            node,parent=found

            if node.right:
                a=deep_copy_tree(el)
                node2,parent2=searchNode(a,i,None)
                new=rotate_left(node2,parent2)
                newroot = new if parent2 is None else a
                c2=encode(newroot)
                edges.add((code,c2))
                if c2 not in seen:
                    unvisited.append(newroot)

            if node.left:
                a=deep_copy_tree(el)
                node2,parent2=searchNode(a,i,None)
                new=rotate_right(node2,parent2)
                newroot = new if parent2 is None else a
                c2=encode(newroot)
                edges.add((code,c2))
                if c2 not in seen:
                    unvisited.append(newroot)

    return len(seen), len(edges)
