# Without recursion 
# for i in range(1,11):
#     print(i)

# With recursion 

def print1to10(n):
    
    if n > 10 :
        return 
    print(n)

    return print1to10(n+1)

print1to10(1)

