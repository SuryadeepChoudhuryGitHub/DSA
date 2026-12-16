class Solution(object):
    def convertTemperature(self, celsius):
        kelvin = float(celsius) + 273.15
        fahrenheit = ((float(celsius)) * 9/5) + 32
        return [kelvin, fahrenheit] 
        