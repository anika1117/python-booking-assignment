capacity = 350
total_bookings = 0
tickets_sold = 0
rejected = 0
while True:
    n = int(input())
    if n == 0:
        break
    if n < 1 or n > 15:
        print("INVALID INPUT")
        continue
    ages = list(map(int, input().split()))
    flag = False
    for age in ages:
        if age < 12:
            flag = True
            break
    if flag:
        print("BOOKING REJECTED-Age restriction")
        rejected += 1
        continue
    if n > capacity:
        print("BOOKING REJECTED-Not enough seats")
        rejected += 1
        continue
    print(f"BOOKING CONFIRMED-{n} tickets")
    capacity -= n
    tickets_sold += n
    total_bookings += 1
print(f"Total Bookings:{total_bookings}")
print(f"Total Tickets Sold:{tickets_sold}")
print(f"Rejected Bookings:{rejected}")
print(f"Remaining Seats:{capacity}")