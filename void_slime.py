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