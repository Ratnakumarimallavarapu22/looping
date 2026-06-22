#mini shopping bill
#input
N = int(input("enter number of items:")) 
prices = list(map(int, input("enter item prices: ").split()))

total = sum(prices)
highest = max(prices)
print("total:", total)
print("highest:", highest)