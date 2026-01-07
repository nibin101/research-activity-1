def generate(n):
    ls=[]
    if (n==0):
        return ["."]

    for i in range(n):
         left=generate(i)
         right=generate(n-1-i)
         for l in left:
             for r in right:
                 ls.append("("+l+",a,"+r+")")
    return ls 

ls=generate(5)

for e in ls:
    print(e)
    
