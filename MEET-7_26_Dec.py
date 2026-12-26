'''
Question 10 ->
10. Number Factorization Prime Building Blocks Printer
Scenario
Math tutor Suresh breaks composite shipment IDs—such as 360—into their prime building blocks multiplied together (2, 2, 2, 3, 3, 5). Repeating division starting from divisor 2 cleanly strips every prime factor in ascending order.
Print all prime factors of 360 in ascending sequence.
1. Divide Out Repeatedly: While divisible by d, record d and divide n by d.
2. Leftover Prime: If remaining n > 1 after checking up to sqrt(n), include it as the ending prime factor.
Problem Requirement
Break a positive whole number into its ascending prime factors with repetition.
Sample Input
Number: 360
Sample Output
Prime Factors of 360: [2, 2, 2, 3, 3, 5]
'''

#code ->
n = 360

def solve10(n):
    arr = []
    while n > 1:
        if n % 2 == 0:
            n //= 2
            arr.append(2)
        elif n % 3 == 0:
            n //= 3
            arr.append(3)
        elif n % 5 == 0:
            n //= 5
            arr.append(5)
        elif n % 7 == 0:
            n //= 7
            arr.append(7)
        elif n % 11 == 0:
            n //= 11
            arr.append(11)
        elif n % 13 == 0:
            n //= 13
            arr.append(13)
        elif n % 17 == 0:
            n //= 17
            arr.append(17)
        else:
            arr.append(n)
            break
    print(arr)
  
solve10(n)

#Code (help) ->
n = 629
def solve10(n):
    arr = []
    d = 2
    while d*d <= n:
        while n%d == 0:
            arr.append(d)
            n //= d
        d += 1

    if n > 1: arr.append(n)
    print(arr)
    
solve10(n)



'''
Question 11 ->
Bank Deposit Batch Multi-Rule Filter With Early Abort
Scenario
Auditor Rekha checks a deposit log ([500, 0, 1200, 99999, 300], where 0 = canceled slip to skip and 99999 = emergency freeze code). Skip canceled 0 slips cleanly, and halt the entire audit immediately if emergency code 99999 shows up.
Print every counted slip, skipped canceled slips, freeze warning, and total valid cash audited before the freeze.
1. Canceled Skip: Skip 0 entries cleanly.
2. Emergency Halt: Stop processing completely upon seeing 99999.
Problem Requirement
Process deposit amounts while skipping 0 entries and aborting completely on sentinel 99999.
Sample Input
Deposits (Rs): [500, 0, 1200, 99999, 300]
Sample Output
Skipped canceled slip
Emergency freeze triggered!
Audited Valid Total: Rs 1700
'''

#code ->
arr = [500, 0, 1200, 99999, 300]

def solve11(arr):

    ans = 0
    for i in arr:
        if i == 0:
            print("Skipped canceled slip")
        elif i == 99999:
            print("Emergency freeze triggered!")
            break
        else:
            ans += i

    print("Audited Valid Total: Rs" , ans)

solve11(arr)


