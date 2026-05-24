from slime import Slime


class JawSlime(Slime):
    """A slime with a large jaw, known for its bite strength and aggression."""

    def __init__(self, name, size, bite_strength, jaw_size, is_aggressive):
        """Initialise a JawSlime with jaw specific attributes."""
        super().__init__(name, size, initial_power=6.0)
        self.bite_strength = bite_strength
        self.jaw_size = jaw_size
        self.is_aggressive = is_aggressive