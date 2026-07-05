import calendar
from datetime import date

current_year = date.today().year

for month in range(1, 13):
    print(calendar.month(current_year, month))
