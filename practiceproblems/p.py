#example:
#1
#2 2
#3 3 3
#4 4 4 4
#5 5 5 5 5
#row1 = prints one 1
#row2 = prints 2's'
#row3 = prints 3's

#n = int(input())
#logic:
#outer loop: rows = range(1, n+1)
#inner loop:col = range(1, row+1)
#print(i, end=' ')
#for i in range(1, n+1):
 #   for j in range(1, i+1):
  #      print(i, end=' ')
   # print()
#n = int(input())
#for row in range(1, n+1):
#    for col in range(1, row+1):
#        print(row, end=' ')
 #   print()



''''''


    #example6:
    #5 4 3 2 1
    #5 4 3 2
    #5 4 3
    #5 4
    #5
    #observation:
   # number always from N
   # ending number decreases in every row
  # logic:
  #n = int(input())
  #row = range(n)


#n = int(input())
#for row in range(1, n+1):
 #   for col in range(1, n-row+2):
  #      print(n-col+1, end=' ')
   # print()

''''''''

#n = int(input())  
#for row in range(n):  #6
 #   for col in range(n, row, -1):
#
 #       print(col, end='')
  #  print()


''''''



#example7:
#A
#B C
#D E F
#G H I J
#K L M N O
#alphabet ascii
#a --->65
#B --->66
#C --->67
#observation:
#task:alphabatical pattern
#logic:

#n = int(input())
#char =  65
#for row in range(1, n+1):
#    for col in range(1, row+1):
#        print(chr(char), end=' ')
 #       char += 1
  #  print()


''''''
    
#n = int(input())
#ch = 65 
#for row in range(1, n+1): #(1,6) = 1,2,3,4,5
#
 #   for col in range(row):range(3) # 0,1,2,3
#print(chr(ch), end='') #A
#ch += 1
#print()



''''''
#example8:odd number triangle
#1
#1 3
#1 3 5
#1 3 5 7

#observe:only odd numbers

#odd = 2*n-1
#logic:
#n = int(input())

#for i in range(1, n+1):

#n = int(input()) #5
#for row in range(1, n+1): # 1,6 i = 4 i = 1,2,3,4,5
#    for col in range(1, row+1): #j = 1,5 = 1,2,3,4
#        odd = 2*col-1 #1,3,5,7
 #       print(odd, end=' ')
  #  print()
    

''''''

#example9:
#    *
#   * *
#  * * * 
# * * * *
#observation:
#spaces = n-1
#stars = i
#logic:

#row | space | star
 #1     4       1
 #2     3       2
 #3     2       3


n = int(input())

for i in range(1, n+1):
    for j in range(n-i):
        print(" ",end="")

    for k in range(i):
        print("*",end=" ")

    print()

    


''''''