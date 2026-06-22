#nested loop
i =  1
while i <= 3:
    j = 1
    while j <= 2:
        print(i,j)  #iteation = 1 (1,1) (1,2)
                    #iteratin = 2 (2,1) (2,2)
        j = j + 1
    i = i + 1

    #why nested loops are used?
    #1.comparing the elements
    #2.grid systems
    #3.games
    #4.patterns
    #5.etc

''''''''

#task:square - star patterns

#****
#****
#****
#****


#n = int(input("enter the number of rows:"))
#m = int(input("eneter the number of columns:"))
#i = 1
#while i <= n:
#    j = 1
 #   while j <= m:
  #      print("*", end="") #end="" is used to print the stars in the same line
   #     j = j + 1
    #print() #to move to the next line after printing m stars
    #i = i + 1

''''''
#how to nested loops are used in for loop
#for i in range(1,4): i = 1
#for j in range(1,3): j = 2
#print(i,j)            #print(1,1) (1,2) 
                      #print(2,1) (2,2)
                      #print(3,1) (3,2)


''''''

#example2:right triangle patterns

#*
#* *
#* * *
#* * * *
#* * * * *

#row == outer loop (1,6)
#col == inner loop(row)

#outer loop
for row in range(1,6): #row = 1,2,3,4,5
    #inner loop
    for col in range(row,row+1):#col = 1,2,3,4,5
        print("*", end=" ") # *
                            #* *
                            #* * *
                            #* * * *
                            #* * * * *

        print()

        ''''''

#example3:number pattern

#1
#1 2
#1 2 3
#1 2 3 4 
#1 2 3 4 5 
row1 = 1
row2 = 2
row3 = 3
row4 = 4
row5 = 5

for row in range(1,6): #row = 1,2,3,4,
    
    for col in range(1,row+1): #col = 1,2,3,4,5
        print(col,end=" ") #1
                            #1 2
                            #1 2 3
                            #1 2 3 4
                            #1 2 3 4 5

    print()

''''''''

    #example4:reverse triangle

    #* * * * *
    #* * * *
    #* * *
    #* *
    #*
    #row = 1 elements = 5
    #row = 2 elements = 4
    #3 = 3 = 3
    #4 = 4 = 2
    #5 = 5 = 1

for row in range(1, 6):
        for col in range(1, 6-row+1):
            print("*", end=" ") #* * * * *
                                #* * * *
                                #* * *
                                #* *
                                #*

        print()



for row in range(5,0,-1):
        for col in range(row):
                  print("*", end=" ")#* * * * *
                                     #* * * *

                                     
        print()