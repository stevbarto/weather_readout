import unittest
from package.weather_module import Weather


class WeatherModuleTestCase(unittest.TestCase):

    def setUp(self):
        """
        Set up function for valid default test values.
        :return: void
        """
        self.array_lengths = 7
        self.fh_array = [78, 76, 80, 82, 85, 79, 75]
        self.fl_array = [75, 70, 75, 76, 75, 70, 69]
        self.wc = 'S'
        self.ws = 8

    def test_normal_vals(self):
        """
        Tests that a weather object can be created with normal values.
        :return: void
        """
        w = Weather(self.fh_array, self.fl_array, self.array_lengths, self.ws, self.wc)

        self.assertEqual(w.calculate_average_fahrenheit_high_temp(), 79.2857131958008)
        self.assertEqual(w.calculate_average_fahrenheit_low_temp(), 72.8571395874023)

    def test_determine_description(self):
        """
        Test that a correct description is returned when a correct code is added in params.
        :return: void
        """
        sunny = 'S'
        partly = 'P'
        cloudy = 'C'
        clear = 'N'

        sunny_w = Weather(self.fh_array, self.fl_array, self.array_lengths, self.ws, 'S')
        self.assertEqual('Sunny', sunny_w.determine_description())

        partly_w = Weather(self.fh_array, self.fl_array, self.array_lengths, self.ws, 'P')
        self.assertEqual(partly_w.determine_description(), 'Partly Cloudy')

        cloudy_w = Weather(self.fh_array, self.fl_array, self.array_lengths, self.ws, 'C')
        self.assertEqual(cloudy_w.determine_description(), 'Cloudy')

        clear_w = Weather(self.fh_array, self.fl_array, self.array_lengths, self.ws, 'N')
        self.assertEqual(clear_w.determine_description(), 'Clear')

    def test_wrong_wc(self):
        """
        Test that a wrong weather code throws a ValueError when instantiating the object.
        :return: void
        """

        wrong_wc = 'z'

        with self.assertRaises(ValueError) as context:
            Weather(self.fh_array, self.fl_array, self.array_lengths, self.ws, wrong_wc)
        self.assertEqual(str(context.exception), 'Invalid weather code!')

    def test_wrong_types(self):
        """
        Test that inputting wrong types for parameters throws ValueErrors on instantiation.
        :return: void
        """

        string_lengths = '7'
        string_fh = ['56', '68', '65', '64', '60', '61', '65']
        string_fl = ['38', '42', '34', '34', '29', '33', '33']
        string_ws = '8'

        int_wc = 9
        double_wc = 9.3

        double_lengths = 7.8
        double_fh = [56.3, 68.1, 65.6, 64.8, 60.4, 61.3, 65.6]
        double_fl = [38.2, 42.6, 34.9, 34.5, 29.3, 33.7, 33.8]
        double_ws = 8.4

        with self.assertRaises(ValueError) as context:
            Weather(self.fh_array, self.fl_array, string_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

        with self.assertRaises(ValueError) as context:
            Weather(self.fh_array, self.fl_array, double_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

        with self.assertRaises(ValueError) as context:
            Weather(string_fh, self.fl_array, self.array_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

        with self.assertRaises(ValueError) as context:
            Weather(double_fh, self.fl_array, self.array_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

        with self.assertRaises(ValueError) as context:
            Weather(self.fh_array, string_fl, self.array_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

        with self.assertRaises(ValueError) as context:
            Weather(self.fh_array, double_fl, self.array_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

        with self.assertRaises(ValueError) as context:
            Weather(self.fh_array, self.fl_array, self.array_lengths, self.ws, int_wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

        with self.assertRaises(ValueError) as context:
            Weather(self.fh_array, self.fl_array, self.array_lengths, self.ws, double_wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

        with self.assertRaises(ValueError) as context:
            Weather(self.fh_array, self.fl_array, self.array_lengths, string_ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

        with self.assertRaises(ValueError) as context:
            Weather(self.fh_array, self.fl_array, self.array_lengths, double_ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more incorrect parameter types!')

    def test_empty_arrays(self):
        """
        Test that inputting empty arrays raises a ValueError on instantiation.
        :return: void
        """
        fh_empty = []
        fl_empty = []

        with self.assertRaises(ValueError) as context:
            Weather(fh_empty, fl_empty, 0, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'Empty data parameters provided!')

        with self.assertRaises(ValueError) as context:
            Weather(fh_empty, fl_empty, 10, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more array length is incorrect!')

    def test_unequal_arrays_populated(self):
        """
        Test that inserting arrays of different lengths raises a ValueError on instantiation.
        :return: void
        """
        fh_bigger = [56, 68, 65, 64, 60, 61, 65]
        fl_smaller = [38, 42, 34, 34, 29, 33]

        fh_smaller = [56, 68, 65, 64, 60, 61]
        fl_bigger = [38, 42, 34, 34, 29, 33, 33]

        with self.assertRaises(ValueError) as context:
            Weather(fh_bigger, fl_smaller, self.array_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more array length is incorrect!')

        with self.assertRaises(ValueError) as context:
            Weather(fh_smaller, fl_bigger, self.array_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more array length is incorrect!')

    def test_unequal_arrays_empty(self):
        """
        Test that inserting full arra with an empty one raises a ValueError on instantiation.
        :return: void
        """
        fh_bigger = [56, 68, 65, 64, 60, 61, 65]
        fl_smaller = []

        fh_smaller = []
        fl_bigger = [38, 42, 34, 34, 29, 33, 33]

        with self.assertRaises(ValueError) as context:
            Weather(fh_bigger, fl_smaller, self.array_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more array length is incorrect!')

        with self.assertRaises(ValueError) as context:
            Weather(fh_smaller, fl_bigger, self.array_lengths, self.ws, self.wc)
        self.assertEqual(str(context.exception), 'One or more array length is incorrect!')


if __name__ == '__main__':
    unittest.main()
