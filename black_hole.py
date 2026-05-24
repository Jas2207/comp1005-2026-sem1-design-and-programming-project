class BlackHole:
    """A black hole created by a VoidSlime, pulls things in and crushes them."""

    def __init__(self, mass, pull_strength):
        """Initialise a black hole with a mass and pull strength."""
        self.mass = mass
        self.pull_strength = pull_strength
        self._is_active = mass > 0

    @property
    def mass(self):
        """Return the mass of the black hole."""
        return self._mass

    @mass.setter
    def mass(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            print("Mass must be a positive number")
            value = 1.0
        self._mass = float(value)
        self._is_active = self._mass > 0

    @property
    def pull_strength(self):
        """Return the pull strength of the black hole."""
        return self._pull_strength

    @pull_strength.setter
    def pull_strength(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            print("Pull strength must be a positive number")
            value = 1.0
        self._pull_strength = float(value)

    @property
    def is_active(self):
        """Return whether the black hole is active."""
        return self._is_active

    def grow(self, amount):
        # adds mass to the black hole
        if amount > 0:
            self.mass += amount

    def crush_rating(self):
        # how powerful the crush is based on mass and pull
        return round(self._mass * self._pull_strength, 2)

    def __str__(self):
        status = "ACTIVE" if self._is_active else "INACTIVE"
        return f"BlackHole [{status}] | Mass: {self._mass} | Pull: {self._pull_strength} | Crush Rating: {self.crush_rating()}"