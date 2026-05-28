# Import the Slime class from another file called slime
from slime import Slime


# Create a new class called JawSlime
# This class inherits from the Slime class
class JawSlime(Slime):

    # Short description of the class
    """A slime with a large jaw, known for its bite strength and aggression."""

    # Constructor method that runs when a JawSlime object is created
    def __init__(self, name, size, bite_strength, jaw_size, is_aggressive):

        # Description of what the constructor does
        """Initialise a JawSlime with jaw specific attributes."""

        # Call the parent class (Slime) constructor
        # and give the slime a default power of 6.0
        super().__init__(name, size, initial_power=6.0)

        # Set the slime's bite strength
        self.bite_strength = bite_strength

        # Set the slime's jaw size
        self.jaw_size = jaw_size

        # Set whether the slime is aggressive or not
        self.is_aggressive = is_aggressive


    # =========================
    # PROPERTIES
    # =========================

    # Getter method for bite_strength
    @property
    def bite_strength(self):
        return self._bite_strength

    # Setter method for bite_strength
    @bite_strength.setter
    def bite_strength(self, value):

        # Check if the value is not a number or is negative
        if not isinstance(value, (int, float)) or value < 0:

            # Print an error message
            print("Bite strength must be a positive number")

            # Set a default value
            value = 1.0

        # Store the value as a float
        self._bite_strength = float(value)


    # Getter method for jaw_size
    @property
    def jaw_size(self):
        return self._jaw_size

    # Setter method for jaw_size
    @jaw_size.setter
    def jaw_size(self, value):

        # Check if the value is invalid
        if not isinstance(value, (int, float)) or value < 0:

            # Print an error message
            print("Jaw size must be a positive number")

            # Set a default value
            value = 1.0

        # Save the value
        self._jaw_size = float(value)


    # Getter method for is_aggressive
    @property
    def is_aggressive(self):
        return self._is_aggressive

    # Setter method for is_aggressive
    @is_aggressive.setter
    def is_aggressive(self, value):

        # Check if the value is not True or False
        if not isinstance(value, bool):

            # Print an error message
            print("is_aggressive must be a boolean")

            # Set a default value
            value = False

        # Save the value
        self._is_aggressive = value


    # Return all numeric attributes in a list
    def _get_numeric_attributes(self):
        return [self._size, self._bite_strength, self._jaw_size]


    # Return all string attributes in a list
    def _get_string_attributes(self):
        return [self._name]


    # Return all boolean attributes in a list
    def _get_boolean_attributes(self):
        return [self._is_aggressive]


    # Create a description of the slime
    def describe(self):

        # Choose the word aggressive or calm
        aggressive = "aggressive" if self._is_aggressive else "calm"

        # Return a sentence describing the slime
        return f"{self._name} is a {aggressive} JawSlime with a jaw size of {self._jaw_size} and bite strength of {self._bite_strength}"