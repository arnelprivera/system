
def two_hours (a, b):
    return a * b


print ("Parking Fee Calculator")
while True:
    try:
        hours = 50
        entry = int (input("Enter Entry Time:"))
        exit = int (input("Enter Exit Time:"))

        if hours >= 0:
            print ("The Total Number of hours stayed:", two_hours(entry, exit))
    except ValueError:
        print ("Invalid Time Format!")
        continue