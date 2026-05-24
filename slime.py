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

class slime (ABC):
    """A volatile slime entity is represented by an abstract base class.
    This class must be inherited by all specialised slime types in order to implement
    the approaches that are abstract. controls power, volatility, size, ID, and name.
    throughout every subclass"""

    _id_counter: int = 1

    def __init__(self, name: str, size: float, initial_power: float = 5.0) -> None:
        """Initialise a Slime with a unique ID, name, size, and base power.
 
        Args:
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

