from slime import Slime


class JawSlime(Slime):
    """A slime with a large jaw, known for its bite strength and aggression."""

    def __init__(self, name, size, bite_strength, jaw_size, is_aggressive):
        """Initialise a JawSlime with jaw specific attributes."""
        super().__init__(name, size, initial_power=6.0)
        self.bite_strength = bite_strength
        self.jaw_size = jaw_size
        self.is_aggressive = is_aggressive
    
#properties 
    @property
    def bite_strength(self):
        return self._bite_strength

    @bite_strength.setter
    def bite_strength(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            print("Bite strength must be a positive number")
            value = 1.0
        self._bite_strength = float(value)

    @property
    def jaw_size(self):
        return self._jaw_size

    @jaw_size.setter
    def jaw_size(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            print("Jaw size must be a positive number")
            value = 1.0
        self._jaw_size = float(value)

    @property
    def is_aggressive(self):
        return self._is_aggressive

    @is_aggressive.setter
    def is_aggressive(self, value):
        if not isinstance(value, bool):
            print("is_aggressive must be a boolean")
            value = False
        self._is_aggressive = value