import datetime as dt

def get_date_info():
    #getting day of year and year
    date_str = dt.date.today()

    yday = date_str.timetuple().tm_yday
    year = date_str.year

    #if Leap Year
    if (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0):
        no_of_day = 366
    else:
        no_of_day = 365

    progress = round(yday / no_of_day * 100, 2)

    return yday, no_of_day, year, progress