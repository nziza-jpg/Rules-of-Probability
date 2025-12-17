#Create the two sets of two guest lists
set1 = {'A', 'B', 'C', 'D', 'E'}
set2 = {'B', 'D', 'V', 'X', 'Y', 'Z'}

#Find the intersection of the two sets
intersection = set1.intersection(set2)

#Converting set into list to find total guests to be invited to party
total_guests = list(intersection)

print("Total guests to be invited to party are: ", len(total_guests))
print("Guest list: ", total_guests)