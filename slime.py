"""
Filename: slime.py
Description: 
Author: Jas Arora 
AU Username: a3034748
GitHub Classroom Username: Jas2207

This is my own work as defined by the Adelaide University's Academic Misconduct Policy.
"""
import math
import random 
from abc import ABC, abstractmethod 

class Slime (ABC):
    """A volatile slime entity is represented by an abstract base class.
    This class must be inherited by all specialised slime types in order to implement
    the approaches that are abstract. controls power, volatility, size, ID, and name.
    throughout every subclass"""

    _id_counter: int = 1

    def __init__(self, name: str, size: float, initial_power: float = 5.0) -> None:
        """Initialise a Slime with a unique ID, name, size, and base power.
 
        Arguments:
            name: The display name of the slime.
            size: The physical size of the slime (must be positive).
            initial_power: The starting power level used in calculations.
        """
        self._id: str = str(Slime._id_counter)
        Slime._id_counter += 1
        self.name = name
        self.size = size
        self._initial_power: float = initial_power
        self._power: float = initial_power
        self._volatility: float = round(random.uniform(0, 10), 2)


 #properties

    @property
    def slime_id(self):
        #Return the slime ID.
        return self._id
 
    @property
    def name(self):
        #Return the slime name.
        return self._name
 
    @name.setter
    def name(self, value):
        if not isinstance(value, str):
            print("Name must be a string")
            value = "Unknown"
        self._name = value
 
    @property
    def size(self):
        #Return the slime size.
        return self._size
 
    @size.setter
    def size(self, value):
        if not isinstance(value, (int, float)) or value <= 0:
            print("Size must be a positive number")
            value = 1.0
        self._size = float(value)
 
    @property
    def volatility(self):
        #Return the volatility level.
        return self._volatility
 
    @property
    def power(self):
        #Return the current power level.
        return self._power

#Abstract Methods

    @abstractmethod
    def _get_numeric_attributes(self):
        # returns list of numeric attributes for power calc
        pass
 
    @abstractmethod
    def _get_string_attributes(self):
        # returns list of string attributes for power calc
        pass
 
    @abstractmethod
    def _get_boolean_attributes(self):
        # returns list of boolean attributes for power calc
        pass
 
    @abstractmethod
    def describe(self):
        # returns a description of the slime
        pass    

    def calculate_power(self):
        """Calculate and update the slime power level."""
        power = self._initial_power
 
        # add all numeric attributes
        for num in self._get_numeric_attributes():
            power += num
 
        # average the string char values and multiply by pi
        strings = self._get_string_attributes()
        if strings:
            total = 0
            count = 0
            for s in strings:
                for ch in s:
                    total += ord(ch)
                    count += 1
            if count > 0:
                power += (total / count) * math.pi
 
        # double if true, halve if false
        for b in self._get_boolean_attributes():
            if b:
                power *= 2
            else:
                power /= 2
 
        self._power = round(power, 2)
        return self._power
    
    def __str__(self):
        return f"{type(self).__name__} | ID: {self._id} | Name: {self._name} | Size: {self._size} | Volatility: {self._volatility} | Power: {self._power}"
 
    def __repr__(self):
        return f"{type(self).__name__}(id={self._id}, name={self._name}, power={self._power})"