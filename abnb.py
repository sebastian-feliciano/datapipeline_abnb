# Reading the csv headers to create the tables for the db

# Calendar.csv
with open('calendar.csv', 'r') as f:
    header = f.readline().strip().split(',')
    row = f.readline().strip().split(',')
    print("Calendar.csv:")
print(f"Header: {header}")
print(f"First row: {row}")

# reviews.csv
with open('reviews.csv', 'r') as f:
    header = f.readline().strip().split(',')
    row = f.readline().strip().split(',')
    print("Reviews.csv:")
print(f"Header: {header}")
print(f"First row: {row}")

# listings.csv
with open('listings-2.csv', 'r') as f:
    header = f.readline().strip().split(',')
    row = f.readline().strip().split(',')
    print("Listings.csv:")
print(f"Header: {header}")
print(f"First row: {row}")
