"""
Filename: main.py
Description: 
Author: 
AU Username: 
GitHub Classroom Username: 

This is my own work as defined by the Adelaide University's Academic Misconduct Policy.
"""

from slime import Slime


# need a simple concrete slime to test with since Slime is abstract
class TestSlime(Slime):

    def _get_numeric_attributes(self):
        return [self._size]

    def _get_string_attributes(self):
        return [self._name]

    def _get_boolean_attributes(self):
        return []

    def describe(self):
        return f"A basic slime called {self._name}"


# milestone 1 - testing base slime
print("--- Milestone 1 ---")

s1 = TestSlime("Gloop", 3.5)
print(s1)
print(s1.describe())

s1.calculate_power()
print(f"Power after calculation: {s1.power}")

s2 = TestSlime("Blobby", 2.0)
print(s2)