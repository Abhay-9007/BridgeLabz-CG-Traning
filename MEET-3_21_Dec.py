'''
Question 9 ->
Smart Thermostat Seasonal Energy Mode Selector
Scenario
At GreenTower Offices, the facility panel selects an air-conditioning mode from season ('S' Summer, 'W' Winter) and current room temperature in Celsius. In Summer: >28 C triggers 'High Cool', 23-28 C triggers 'Eco Cool', <23 C triggers 'Fan Only'. In Winter: <16 C triggers 'High Heat', 16-22 C triggers 'Eco Heat', >22 C triggers 'Fan Only'.
Determine the active mode for Summer at 26 C and display recommended target temperature.
Season Choice: Branch cleanly on 'S' vs 'W'.
Temp Thresholds: Apply matching cooling/heating bands and display active mode.
Problem Requirement
Select the thermostat operating mode from season letter and indoor temperature.
Sample Input
Season: 'S' (Summer) | Room Temp: 26 C
Sample Output
Season: Summer | Temp: 26 C -> Mode: Eco Cool
'''

# Code ->
season = 'S'
temperature = 26
def solve9(season, temperature):
    season = season.lower()
    
    if season == 's':
        mode = "Fan Only"
        if temperature > 28:
            mode = "High Cool"
        elif temperature >= 23:
            mode = "Eco Cool"
    elif season == 'w':
        mode = "Fan Only"
        if temperature < 16:
            mode = "High Heat"
        elif temperature <= 22:
            mode = "Eco Heat"
    else:
        mode = "Invalid Season"

    print("Mode =", mode)
        
solve9(season, temperature)


'''Question 10 ->
Combined Access Rights Checker (View, Edit, Delete)
Scenario
At ArchiveVault, compact numeric permission masks encode three rights inside one single number: 1 = View, 2 = Edit, and 4 = Delete. For example, permission code 5 combines View (1) and Delete (4).
Test permission code 5 against each right independently using paired number-flag checks and print Yes/No beside each right.
1. Flag Weights: View = 1, Edit = 2, Delete = 4.
2. Separate Checks: Report Yes or No for View, Edit, and Delete independently.
Problem Requirement
Decode numeric permission flags (1=View, 2=Edit, 4=Delete) using paired number-flag checks.
Sample Input
Permission Code: 5
Sample Output: View: YES Edit: YES Delete: NO
'''

#Code ->
permission = 3
def solve10(permission):
    if permission & 1 != 0: print("View: YES")
    else: print("View: NO")
    if permission & 2 != 0: print("Edit: YES")
    else: print("Edit: NO")
    if permission & 4 != 0: print("Delete: YES")
    else: print("Delete: NO")
    
solve10(permission)


'''Question 11 ->
University Ending Score & Honors Standing Converter
Scenario
At Meridian Institute, ending standing combines 3 numeric subject marks (out of 100) into a percentage, converts percentage to a 10-point score (percentage / 10.0), and checks honors: >= 8.5 earns 'First Division with Distinction' (only if every single subject mark is >= 50), >= 6.0 earns 'First Division', >= 4.0 earns 'Pass', and below 4.0 (or any subject < 40) earns 'Fail'.
Evaluate subject marks 92, 88, and 90 and display percentage, 10-point score, and ending standing.
1. Subject Floor: Any subject strictly below 40 forces 'Fail' regardless of average.
2. Honors Floor: Distinction requires 10-point score >= 8.5 AND every subject >= 50.
Problem Requirement
Convert 3 subject marks to percentage, 10-point score, and academic standing obeying subject floors.
Sample Input
Marks: 92, 88, 90
Sample Output
Percentage: 90.00% | Score: 9.00/10 | Standing: First Division with Distinction
'''

#Code ->
m1 = 92
m2 = 88
m3 = 90
def solve11(m1, m2, m3):
    total = m1 + m2 + m3
    percentage = total / 3
    score = percentage / 10

    if m1 < 40 or m2 < 40 or m3 < 40:
        standing = "Fail"
    elif score >= 8.5 and m1 >= 50 and m2 >= 50 and m3 > 50:
        standing = "First Division witih Distinction"
    elif score >= 6.0:
        standing = "First Division"
    elif score >= 4.0:
        standing = "Pass"
    else:
        standing = "Fail"

    print("Percentage =", percentage)
    print("Score =", score)
    print("Standing =", standing)
    
solve11(m1, m2, m3)


''' Question 12 ->
Water Supply Meter Tiered Commercial Bill
Scenario
CityWater bills shops in kiloliters: 0-20 kL @ Rs 15, 21-50 kL @ Rs 28, above 50 kL @ Rs 42. Shops using under 15 kL earn a Rs 100 conservation rebate; shops exceeding 60 kL pay a 12% water-stress levy on the usage charge.
Calculate the bill for a restaurant consuming 65 kL for the current month.
1. Progressive Slabs: First 20 @ Rs 15, next 30 @ Rs 28, remainder @ Rs 42.
2. Rebate / Levy: Under 15 kL deducts Rs 100; above 60 kL adds 12% levy on usage charge.
Problem Requirement
Compute a commercial water bill across three progressive slabs plus rebate or high-usage levy.
Sample Input
Usage: 65 kL
Sample Output
Usage Charge: Rs 1770.00 | Levy (12%): Rs 212.40 | Total: Rs 1982.40
'''

#Code ->
usage = 65
def solve12(usage):
    cost = 0
    if usage > 0 and usage < 20:
        cost += usage * 15
    elif usage > 20 and usage < 50:
        cost += 20 * 15
        cost += (usage-20) * 28
    elif usage > 50:
        cost += 20 * 15
        cost += 30 * 28
        cost += (usage-50) * 42
        
    print("Usage Charge =", cost)
    
    if usage < 15: 
        cost -= 100 # Rebate relexation
        print("Rebate = -100")
    if usage > 60: 
        levy = cost * 0.12 # 12% Levy additoin
        cost += levy
        print("Levy =", levy)

    print("Total Charge =", cost)
    
solve12(usage)


'''Question 13 ->
Exact Change Coin & Note Minimum Breakdown
Scenario
At Central Metro Vending, customers insert large notes and expect exact change in the fewest Indian notes/coins from Rs 500, 200, 100, 50, 20, 10, 5, 2, and 1.
Compute change owed when a passenger pays Rs 2000 for a Rs 637 ticket and display the count of each note and coin handed back.
Change Owed: Paid amount minus ticket fare.
Greedy Division: Divide and take remainder sequentially from Rs 500 down to Re 1.
Problem Requirement
Calculate exact change from Rs 2000 minus Rs 637 broken into standard Rupee denominations.
Sample Input
Paid: Rs 2000 | Ticket Fare: Rs 637
Sample Output
Change Owed: Rs 1363 500x2 | 200x1 | 100x1 | 50x1 | 10x1 | 2x1 | 1x1
'''

#Code ->
amount = 2000
fare = 637
def solve13(amount, fare):
    notes = [500, 200, 100, 50, 20, 10, 5, 2, 1]
    change = amount - fare
    print("Change: ", change)
    for i in notes:
        count = change // i
        change = change % i
        print(i, "X", count)

    
solve13(amount, fare)

