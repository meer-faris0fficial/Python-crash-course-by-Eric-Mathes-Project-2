# A CSV file stands for Comma-Separated Values file it is a tabular data file through python we can read its data

import csv

filename = 'data/sitka_weather_07-2018_simple.csv'
with open(filename) as f:
    reader = csv.reader(f)
    header_row = next(reader)
    print(header_row) # give only the header row
    
     