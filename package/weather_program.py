from weather_module import Weather


def weather_program():
    """
    Entry point for the Python version of the weather program application.

    Translated from the original FORTRAN application provided as part of D793 Formal
    Languages Overview with Western Governors University.  This program instantiates
    a weather module class and executes the intrinsic logic of the class.

    :return: void
    """

    fh = [78, 76, 80, 82, 85, 79, 75]
    fl = [75, 70, 75, 76, 75, 70, 69]
    ws = 9
    number_temperatures = 7
    wc = 'P'

    w = Weather(fh, fl, number_temperatures, ws, wc)

    w.determine_description()
    print(w.display_today_weather())
    print(w.display_weekly_weather())


if __name__ == '__main__':
    weather_program()
