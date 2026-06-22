#hollow sandglass pattern
n = int(input())

# Upper half
for i in range(n):
    
    # Spaces before stars
    for j in range(i):
        print(" ", end="")
    
    # Stars and hollow spaces
    for j in range(n - i):
        
        if i == 0 or j == 0 or j == (n - i - 1):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    
    print()

# Lower half
for i in range(n - 2, -1, -1):
    
    # Spaces before stars
    for j in range(i):
        print(" ", end="")
    
    # Stars and hollow spaces
    for j in range(n - i):
        
        if i == 0 or j == 0 or j == (n - i - 1):
            print("*", end=" ")
        else:
            print(" ", end=" ")
    
    print()
