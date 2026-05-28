# importing the Slime class from another file
from slime import Slime

# importing the BlackHole class from another file
from black_hole import BlackHole


# creating a new class called VoidSlime
# it inherits from the Slime class
class VoidSlime(Slime):
    """A void slime that creates and feeds into a black hole."""

    # constructor method runs when a new VoidSlime object is made
    def __init__(self, name, size, void_energy, is_consuming, black_hole):

        # calls the parent Slime class constructor
        # gives the slime a starting power of 7.0
        super().__init__(name, size, initial_power=7.0)

        # setting the special attributes for VoidSlime
        self.void_energy = void_energy
        self.is_consuming = is_consuming
        self._black_hole = black_hole

    # getter method for void_energy
    @property
    def void_energy(self):
        return self._void_energy

    # setter method for void_energy
    # checks if the value is valid before saving it
    @void_energy.setter
    def void_energy(self, value):

        # makes sure value is a positive number
        if not isinstance(value, (int, float)) or value < 0:
            print("Void energy must be a positive number")

            # default value if input is invalid
            value = 1.0

        # stores the value as a float
        self._void_energy = float(value)

    # getter method for is_consuming
    @property
    def is_consuming(self):
        return self._is_consuming

    # setter method for is_consuming
    @is_consuming.setter
    def is_consuming(self, value):

        # checks that the value is either True or False
        if not isinstance(value, bool):
            print("is_consuming must be a boolean")

            # default value if invalid
            value = False

        self._is_consuming = value

    # getter method for black_hole
    @property
    def black_hole(self):
        return self._black_hole
    

    # method that feeds energy into the black hole
    def feed_black_hole(self):

        # only feeds the black hole if consuming is True
        if self._is_consuming:

            # grows the black hole using void energy
            self._black_hole.grow(self._void_energy)

            # returns the amount of energy used
            return self._void_energy

        # returns 0 if not consuming
        return 0.0

    # calculates the slime's total power
    def total_power(self):

        # adds slime power and black hole crush rating together
        return round(self._power + self._black_hole.crush_rating(), 2)

    # returns numeric attributes in a list
    def _get_numeric_attributes(self):
        return [self._size, self._void_energy]

    # returns string attributes in a list
    def _get_string_attributes(self):
        return [self._name]

    # returns boolean attributes in a list
    def _get_boolean_attributes(self):
        return [self._is_consuming]

    # returns a description of the VoidSlime object
    def describe(self):

        # chooses the correct word depending on consuming state
        consuming = "consuming" if self._is_consuming else "dormant"

        # returns a formatted sentence describing the slime
        return f"{self._name} is a {consuming} VoidSlime with void energy of {self._void_energy} and black hole [{self._black_hole}]"