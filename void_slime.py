from slime import Slime
from black_hole import BlackHole


class VoidSlime(Slime):
    """A void slime that creates and feeds into a black hole."""

    def __init__(self, name, size, void_energy, is_consuming, black_hole):
        """Initialise a VoidSlime with void specific attributes."""
        super().__init__(name, size, initial_power=7.0)
        self.void_energy = void_energy
        self.is_consuming = is_consuming
        self._black_hole = black_hole

    @property
    def void_energy(self):
        return self._void_energy

    @void_energy.setter
    def void_energy(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            print("Void energy must be a positive number")
            value = 1.0
        self._void_energy = float(value)

    @property
    def is_consuming(self):
        return self._is_consuming

    @is_consuming.setter
    def is_consuming(self, value):
        if not isinstance(value, bool):
            print("is_consuming must be a boolean")
            value = False
        self._is_consuming = value

    @property
    def black_hole(self):
        return self._black_hole
    

    def feed_black_hole(self):
        # feeds void energy into the black hole to grow it
        if self._is_consuming:
            self._black_hole.grow(self._void_energy)
            return self._void_energy
        return 0.0

    def total_power(self):
        # combines slime power with black hole crush rating
        return round(self._power + self._black_hole.crush_rating(), 2)

    def _get_numeric_attributes(self):
        return [self._size, self._void_energy]

    def _get_string_attributes(self):
        return [self._name]

    def _get_boolean_attributes(self):
        return [self._is_consuming]

    def describe(self):
        consuming = "consuming" if self._is_consuming else "dormant"
        return f"{self._name} is a {consuming} VoidSlime with void energy of {self._void_energy} and black hole [{self._black_hole}]"