
"""
Question 1 ->
Spiral Clockwise 3x3 Warehouse Shelf Walk
Scenario
Inside a 3-by-3 square shelf grid ([[1,2,3],[4,5,6],[7,8,9]]), inventory drone Zippy inspects every bin strictly along a clockwise inward spiral—top row left-to-right, right column top-to-bottom, bottom row right-to-left, left column bottom-to-top, then the center cell.
Track top, bottom, left, and right boundaries narrowing inward until every cell has been visited once.
1. Boundary Shrink: Sweep top row (top++), right col (right--), bottom row (bottom--), left col (left++).
2. Output: Print all 9 visited bin numbers in spiral order.
Problem Requirement
Visit and print every cell of a 3-by-3 grid in clockwise inward spiral order.
Sample Input
3x3 Grid: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Sample Output
Spiral Order: [1, 2, 3, 6, 9, 8, 7, 4, 5]
"""

#Code ->
grid = (
    [1,2,3],
    [4,5,6],
    [7,8,9]
)

def solve1(grid):
    ans = grid[0]
    ans.append(grid[1][2])
    ans.append(grid[2][2])
    ans.append(grid[2][1])
    ans.append(grid[2][0])
    ans.append(grid[1][0])
    ans.append(grid[1][1])

    print(ans)

solve1(grid)


'''
Question 2 ->
Grid 90-Degree Clockwise Floor Plan Rotator
Scenario
Architect Diya rotates a 3-by-3 floor-plan grid ([[1,2,3],[4,5,6],[7,8,9]]) exactly 90 degrees clockwise so the top entrance faces right instead.
Swap row and column positions, then reverse every row left-to-right to achieve the crisp 90-degree clockwise rotation in place.
1. Two-Step Rotation: First flip across main diagonal, then reverse each row left to right.
2. Print: Display all 3 rotated rows.
Problem Requirement
Rotate a 3-by-3 square grid 90 degrees clockwise in place and print the rotated rows.
Sample Input
Original: [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Sample Output
Rotated 90 Clockwise:
[7, 4, 1]
[8, 5, 2]
[9, 6, 3]
'''

#Code ->
grid = (
    [1,2,3],
    [4,5,6],
    [7,8,9]
)

def solve2(grid):
    ans = []
    for i in zip(*grid):
        ans.append(i[::-1])
    print(ans)

solve2(grid)



'''
Question 3 ->
Terrain Map Saddle-Point Lookout Spotter
Scenario
Hiker Arjun searches a 3-by-3 elevation grid ([[3,7,8],[9,11,13],[15,16,17]]) for a special saddle lookout—a point that is strictly the lowest elevation in its own row AND simultaneously the highest elevation in its own column.
Check each row's minimum value and verify whether that exact cell is also the maximum in its column.
1. Dual Condition: Cell must be minimum in its row and maximum in its column.
2. Output: Print the value and 1-based row/column position.
Problem Requirement
Find the saddle point (row minimum and column maximum) inside a 3-by-3 elevation grid.
Sample Input
Grid: [[3, 7, 8], [9, 11, 13], [15, 16, 17]]
Sample Output
Saddle Point: 15 at (Row 3, Col 1)
'''

#Code ->
grid = (
    [3,7,8],
    [9,11,13],
    [15,16,17]
)

def solve3(grid):
    grid2 = []

    for i in zip(*grid):
        grid2.append(list(i))

    for i in range(len(grid)):
        for j in range(len(grid)):
            if min(grid[i]) == max(grid2[j]):
                print(f"Saddle Point: {min(grid[i])} at (Row {i+1}, Col {j+1})")
                return
    else:
        print("No Saddle Point")

solve3(grid)



'''
Question 4->
Number Triangle Pascal Rows Builder (5 Rows)
Scenario
Math teacher Anita draws 5 symmetrical rows of Pascal's counting triangle on the chalkboard: Row 1 is [1], Row 2 is [1, 1], Row 3 is [1, 2, 1], and every inner entry equals the sum of the two entries directly above it.
Construct all 5 rows neatly and display each row.
1. Outer Edges: Every row starts and ends with 1.
2. Inner Rule: Entry (r, c) equals (r-1, c-1) plus (r-1, c).
Problem Requirement
Generate and print the first 5 rows of Pascal's number triangle.
Sample Input
Rows: 5
Sample Output
1
1 1
1 2 1
1 3 3 1
1 4 6 4 1
'''

#Code ->
row = 5
def solve4(row):
    if row < 0: return []
      
    ans = [[1]]
    for i in range(row-1):
        t = []
        n = 0
        if ans: n = len(ans[-1])
        for i in range(1, n):
            a = 0
            if 0 <= i < n: a = ans[-1][i]
            b = 0
            if 0 <= i < n: b = ans[-1][i-1]
            t.append(a+b)
            
        ans.append([1] + t + [1]) 
    
    for i in ans:
        print(*i)

solve4(row)



'''
Question 5->
Daily Profit Best Unbroken Streak Total
Scenario
Shop owner Harish records daily net profit/loss across 8 bumpy days: [-2, 1, -3, 4, -1, 2, 1, -5] hundreds. He wants to know the highest combined total earned across any single unbroken run of consecutive days.
Track current streak sum resetting to current day whenever adding yesterday makes things worse, keeping the all-time best streak seen.
1. Extend or Restart: Choose max(current day alone, running streak + current day).
2. Peak Total: Save and print the maximum unbroken streak total.
Problem Requirement
Find the largest sum earned across any contiguous stretch of daily profit/loss entries.
Sample Input
Daily Profit/Loss: [-2, 1, -3, 4, -1, 2, 1, -5]
Sample Output
Best Unbroken Streak Total: 6
'''

#Code ->
arr = [-2, 1, -3, 4, -1, 2, 1, -5]
def solve5(row):
    s = 0
    ans = 0
    for i in arr:
        s = max(s, 0)
        s += i
        ans = max(ans, s)

    print("Best Unbroken Streak Total:", ans)

solve5(arr)

'''
Question 6->
Grid Row-Zero Cleaner (Without Chain Reaction)
Scenario
At GridLogic, a 3-by-3 status sheet ([[1,1,1],[1,0,1],[1,1,1]]) flags failed sectors using 0. Whenever a 0 appears, its entire row and entire column must turn to 0—careful not to turn the whole sheet into zeros accidentally while sweeping!
First record which rows and columns hold an original 0, then apply the zeroing cleanly in a second pass.
1. Two-Pass Rule: Record zero rows and zero columns separately before overwriting.
2. Print: Display all 3 updated rows.
Problem Requirement
Zero out every row and column containing an original 0 inside a 3-by-3 grid without cascading.
Sample Input
Grid: [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
Sample Output
[1, 0, 1]
[0, 0, 0]
[1, 0, 1]

'''

#Code ->
arr = [[1,1,1], [1,0,1], [1,1,1]]

def solve(arr):
    seeni = set()
    seenj = set()
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if arr[i][j] == 0:
                seeni.add(i)
                seenj.add(j)
            
    # print(seeni)
    # print(seenj)
    
    for i in range(len(arr)):
        for j in range(len(arr[0])):
            if i in seeni or j in seenj:
                arr[i][j] = 0
            
    for i in arr:
        print(i)

solve(arr)





