"""
One Hour Practice on Ejet.ai.
"""


'''
Question 7->
Stock Price Single Buy-Then-Sell Best Profit
Scenario
Investor Neha reviews daily share prices across 6 trading days ([70, 15, 50, 30, 65, 40]). She may buy on one day and sell strictly
on a later day to earn the largest single-trade profit possible (or 0 if prices only drop).
Track the lowest buying price seen so far as you step forward and compare today's potential sale profit against the best seen.
1. Buy Before Sell: Always update minimum price seen strictly up to today.
2. Output: Print best profit and buy/sell prices.
Problem Requirement
Find the maximum profit from one buy followed by one later sell across 6 daily prices.
Sample Input
Daily Prices (Rs): [70, 15, 50, 30, 65, 40]
Sample Output
Best Trade Profit: Rs 50 (Buy @ Rs 15, Sell @ Rs 65)
'''

#Code ->
arr = [70, 15, 50, 30, 65, 40]

def solve7(arr):
    ans = 0
    buy = arr[0]
    for i in arr:
        buy = min(buy, i)
        ans = max(ans, i - buy)
    # print(ans)
    print(f"Best Trade Profit: Rs {ans} (Buy @ Rs {buy}, Sell @ Rs {ans + buy})")
    
solve7(arr)



'''
Question 8->
Number Line Longest Consecutive Run Spotter
Scenario
Race coordinator Vikram receives mixed finish-badge numbers ([100, 4, 200, 1, 3, 2]) and looks for the length of the longest consecutive whole-number run (here 1, 2, 3, 4 gives length 4).
Sort or inspect neighbors in place and count consecutive +1 steps (ignoring duplicates) to print the longest run length.
1. Ignore Duplicates: Repeated equal values do not break or inflate a streak.
2. Output: Print longest consecutive whole-number sequence length.
Problem Requirement
Find the longest unbroken consecutive whole-number sequence length inside an unsorted list.
Sample Input
Badge Numbers: [100, 4, 200, 1, 3, 2]
Sample Output
Longest Consecutive Run Length: 4
'''

#Code ->
arr = [100, 4, 200, 1, 3, 2]

def solve8(arr):
    arr = list(set(arr))
    arr.sort()
    # print(arr)

    s = arr[0]
    ans = 0
    streak = 1
    for i in arr[1:]:
        if s + 1 == i: streak += 1
        else: streak = 1
        ans = max(ans, streak)
        s = i

    print("Longest Consecutive Run Length:", ans)
    
solve8(arr)



'''
Question 9->
Hollow Symmetrical Diamond Star Frame Printer
Scenario
Craft fair designer Maya stencils a neat 7-row symmetrical hollow diamond using '*' edges and blank inner spaces—widening from Row 1 to Row 4, then mirroring cleanly back down to Row 7.
Print the full upper and lower halves using nested spacing and border rules.
Symmetry: Half-height 4 builds 7 rows total (rows 1..4 up, 3..1 down).
Hollow Edges: Only outer star borders print '*' while inner cells stay spaces.
Problem Requirement
Print a 7-row hollow symmetrical star diamond using nested repetitions.
Sample Input
Half Height: 4 (Total 7 rows)
Sample Output
   *   
  * *  
 *   * 
*     *
 *   * 
  * *  
   *   
'''

#Code ->
n = 4

def solve9(n):
    l = n*2-1
    for i in range(l):
        for j in range(l):
            if i+j == 3 or abs(i-j) == 3 or i+j == 9: print("*", end="")
            else: print(" ", end="")
        print()
    
solve9(n)
