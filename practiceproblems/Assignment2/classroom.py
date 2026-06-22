#classroom clap counter
#input
N = int(input("enter number of students:"))
claps = list(map(int, input("enter claps:").split()))
#calculate total and average
total_claps = sum(claps)
average_claps = total_claps / N
#output
print("total claps:", total_claps)
print("average claps:", average_claps)