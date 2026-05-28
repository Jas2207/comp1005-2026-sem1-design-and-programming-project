# This class represents a Black Hole object
class BlackHole:
    """A black hole created by a VoidSlime, pulls things in and crushes them."""

    # Constructor method - runs when a new BlackHole is created
    def __init__(self, mass, pull_strength):
        """Initialise a black hole with a mass and pull strength."""

        # Set the mass using the setter method
        self.mass = mass

        # Set the pull strength using the setter method
        self.pull_strength = pull_strength

        # The black hole is active if its mass is greater than 0
        self._is_active = mass > 0

    # Getter method for mass
    @property
    def mass(self):
        """Return the mass of the black hole."""

        # Return the private mass value
        return self._mass

    # Setter method for mass
    @mass.setter
    def mass(self, value):

        # Check if the value is not a number or is negative
        if not isinstance(value, (int, float)) or value < 0:

            # Print an error message if invalid
            print("Mass must be a positive number")

            # Set a default value
            value = 1.0

        # Store the value as a float
        self._mass = float(value)

        # Update whether the black hole is active
        self._is_active = self._mass > 0

    # Getter method for pull strength
    @property
    def pull_strength(self):
        """Return the pull strength of the black hole."""

        # Return the private pull strength value
        return self._pull_strength

    # Setter method for pull strength
    @pull_strength.setter
    def pull_strength(self, value):

        # Check if the value is invalid
        if not isinstance(value, (int, float)) or value < 0:

            # Print an error message
            print("Pull strength must be a positive number")

            # Set a default value
            value = 1.0

        # Store the value as a float
        self._pull_strength = float(value)

    # Getter method for checking if the black hole is active
    @property
    def is_active(self):
        """Return whether the black hole is active."""

        # Return True or False
        return self._is_active

    # Method to increase the black hole's mass
    def grow(self, amount):

        # Only add mass if the amount is positive
        if amount > 0:

            # Increase the mass
            self.mass += amount

    # Method to calculate how powerful the black hole is
    def crush_rating(self):

        # Multiply mass by pull strength and round to 2 decimal places
        return round(self._mass * self._pull_strength, 2)

    # String method - controls what prints when the object is displayed
    def __str__(self):

        # Set status depending on whether the black hole is active
        status = "ACTIVE" if self._is_active else "INACTIVE"

        # Return a formatted string showing the black hole information
        return f"BlackHole [{status}] | Mass: {self._mass} | Pull: {self._pull_strength} | Crush Rating: {self.crush_rating()}"