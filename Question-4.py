import csv
import ast

data = ast.literal_eval(input())
rows = []

with open("studentsq.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerows(data)
