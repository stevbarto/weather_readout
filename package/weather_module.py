import numpy as np
from enum import Enum


class Weather:

    def __init__(self, fh_array, fl_array, array_lengths, ws, wc):
        """
        Creates a weather class object with the parameters below.

        :param fh_array: int array of Fahrenheit high temperatures
        :param fl_array: int array of Fahrenheit low temperatures
        :param array_lengths: int length of each array (must match)
        :param ws: int miles per hour wind speed value
        :param wc: string weather code (must match enum weather_type keys)
        """
        self.f_high_array = fh_array
        self.f_low_array = fl_array
        self.ws_mph = ws
        self.number_temperatures = array_lengths
        self.w_code = wc
        self.description = ' '

        if not self.check_parameters():
            raise ValueError('One or more incorrect parameter types!')

        members = [member.name for member in WeatherType]

        if self.w_code not in [member.name for member in WeatherType]:
            raise ValueError('Invalid weather code!')

        if len(fh_array) != array_lengths or len(fl_array) != array_lengths:
            raise ValueError('One or more array length is incorrect!')
        elif array_lengths == 0:
            raise ValueError('Empty data parameters provided!')

    def calculate_average_fahrenheit_high_temp(self):
        """
        Calculate the Fahrenheit average high temperature from the included temp data.
        :return: float average high.
        """
        high_array = np.array(self.f_high_array, dtype=np.float32)

        hisum = np.sum(high_array, dtype=np.float32)

        hisum = np.int32(hisum)

        avghi = np.float32(hisum) / np.float32(self.number_temperatures)

        return self.round_value(float(avghi))

    def calculate_average_fahrenheit_low_temp(self):
        """
        Calculate the Fahrenheit average low temperature from the included temp data.
        :return: float average low.
        """
        low_array = np.array(self.f_low_array, dtype=np.float32)

        losum = np.sum(low_array, dtype=np.float32)

        losum = np.int32(losum)

        avglo = np.float32(losum) / np.float32(self.number_temperatures)

        return self.round_value(float(avglo))

    def find_weekly_fahrenheit_high_temp(self):
        """
        Return the Fahrenheit high temperature from the temp data.
        :return: int high temp
        """
        return max(self.f_high_array)

    def find_weekly_fahrenheit_low_temp(self):
        """
        Return the Fahrenheit low temperature from the temp data.
        :return: int low temp
        """
        return min(self.f_low_array)

    def determine_description(self):
        """
        Return the weather description string based on the weather code set on instantiation.
        :return: string weather description
        """
        return WeatherType[self.w_code].value

    def display_today_weather(self):
        """
        Display today's weather data.
        :return: string weather display
        """
        # print('SUNDAY FORECAST')
        # print(f'High: {self.f_high_array[0]} (F) Low: {self.f_low_array[0]} (F)\n')

        return f"""SUNDAY FORECAST
High:           {self.f_high_array[0]}  (F) Low:           {self.f_low_array[0]}  (F)
"""

    def display_weekly_weather(self):
        """
        Display the weather for the week.
        :return: string week weather display
        """
        days = ['Sunday ', 'Monday ', 'Tuesday ', 'Wednesday ', 'Thursday ', 'Friday ', 'Saturday ']

        forecast = f"""THE WEEKLY FORECAST
Average Hi:     {self.calculate_average_fahrenheit_high_temp()}
Average Low:    {self.calculate_average_fahrenheit_low_temp()}

Highest Weekly Temperature:           {self.find_weekly_fahrenheit_high_temp()}  (F)
Lowest Weekly Temperature:            {self.find_weekly_fahrenheit_low_temp()}  (F)

"""

        for i in range(self.number_temperatures):
            forecast = forecast + f'{days[i]}\n'
            forecast = forecast + f'High:           {self.f_high_array[i]}  (F) Low:           {self.f_low_array[i]}  (F)\n\n'

        return forecast

    def check_parameters(self):
        """
        Check the parameters input in the object for type correctness.
        :return: boolean correct types
        """
        if type(self.ws_mph) != int or type(self.number_temperatures) != int:
            return False
        elif type(self.w_code) != str:
            return False
        elif not self.is_int_array(self.f_high_array) or not self.is_int_array(self.f_low_array):
            return False

        return True

    @staticmethod
    def is_int_array(array):
        """
        Determine if the provided array contains all integers.
        :param array: values to check
        :return: boolean all int values
        """
        for item in array:
            if type(item) != int:
                return False

        return True

    @staticmethod
    def round_value(value, digits=7):
        """
        Perform rounding on a float value to the specified accuracy.
        Defalut is 7 decimal places.
        :param value: float value to be rounded
        :param digits: int number of decimal places
        :return: float rounded to specified accuracy
        """
        return np.float32(np.round(value, digits))


class WeatherType(Enum):
    """
    Weather type class, holds weather type descriptions.
    Valid keys:  S, P, C, N
    """
    S = 'Sunny'
    P = 'Partly Cloudy'
    C = 'Cloudy'
    N = 'Clear'
