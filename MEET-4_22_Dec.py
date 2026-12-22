'''
Question 14 ->
Train Arrival 24-Hour Time Addition With Day Wrap
Scenario
Station announcer Meera adds a train's travel duration (in minutes) onto its departure time (24-hour HH and MM) 
to announce the exact arrival clock time and note how many days later it arrives.
Starting at 22:45 with a 195-minute journey, compute exact arrival day offset and HH:MM.
1. Convert to Total Minutes: (hour * 60 + minute) + duration.
2. Wrap Days: Days ahead = total / 1440; remaining minutes split back into HH and MM.
Problem Requirement
Add travel minutes onto a 24-hour departure time and compute arrival time and day rollover.
Sample Input
Departure: 22:45 | Travel Duration: 195 minutes
Sample Output
Arrival Time: 02:00 (+1 day)
'''

#Code ->
hour = 22
minute = 45
time = 195

def solve14(hour, minute, time):
    hmin = hour * 60
    total_time = hmin + minute + time
    isnextday = total_time // 1440
    new_time = total_time % 1440
    # print(new_time)
    new_hour = new_time // 60
    new_time %= 60
    
    def timex(x):
        if x < 10: return "0" + str(x)
        return x
        
    print(f"Arrival Time: {timex(new_hour)}:{timex(new_time)} (+{isnextday} Day)")
    
solve14(hour, minute, time)


'''
Question 15 ->
15. Parcel Delivery Priority Lane Score Assigner
Scenario
Before morning dispatch, supervisor Rakesh computes a simple numeric priority rating: fragile adds +40 points, perishable adds +50 points, express adds +30 points, and distance over 200 km adds +20 points. Ratings >= 80 label 'Tier-1 Urgent', 40-79 label 'Tier-2 Fast', and <40 label 'Tier-3 Standard'.
Evaluate a fragile, express, 250 km parcel (non-perishable) and print its score and label.
1. Additive Points: Fragile (+40), Perishable (+50), Express (+30), Distance > 200 km (+20).
2. Tiers: >=80 Urgent, >=40 Fast, <40 Standard.
Problem Requirement
Sum conditional priority points for a shipment and assign its urgency tier.
Sample Input
Fragile: Yes | Perishable: No | Express: Yes | Distance: 250 km
Sample Output
Priority Score: 90 | Tier: Tier-1 Urgent
'''

#Code ->
fragile = True
perishable = False 
express = True  
distance = 250

def solve15(fragile, perishable, express, distance):
    rating = 0
    if fragile: rating += 40
    if perishable: rating += 50
    if express: rating += 30
    if distance: rating += 20

    if rating >= 80:
        print(f"Priority Score: {rating} | Tier: Tier-1 Urgent")
    elif rating > 40 and rating < 79:
        print(f"Priority Score: {rating} | Tier-2 Fast'")
    elif rating < 40:
        print(f"Priority Score: {rating} | Tier-3 Standard")
    else:
        print("Something is not right...")
    
    
solve15(fragile, perishable, express, distance)


