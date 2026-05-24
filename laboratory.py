from jaw_slime import JawSlime
from void_slime import VoidSlime
from black_hole import BlackHole


class Laboratory:
    """A laboratory that stores and manages slime experiments."""

    def __init__(self, lab_name):
        """Initialise the laboratory with an empty experiments dictionary."""
        self.lab_name = lab_name
        self._experiments = {}

    @property
    def lab_name(self):
        """Return the lab name."""
        return self._lab_name

    @lab_name.setter
    def lab_name(self, value):
        if not isinstance(value, str):
            print("Lab name must be a string")
            value = "Unknown Lab"
        self._lab_name = value

    @property
    def experiments(self):
        """Return the experiments dictionary."""
        return self._experiments

    def _register(self, slime):
        # adds a slime to the experiments dictionary
        self._experiments[slime.slime_id] = slime

    def create_jaw_slime(self, name, size, bite_strength, jaw_size, is_aggressive):
        # creates a jaw slime and adds it to the experiments
        slime = JawSlime(name, size, bite_strength, jaw_size, is_aggressive)
        self._register(slime)
        return slime
    
    def create_void_slime(self, name, size, void_energy, is_consuming, mass, pull_strength):
        # creates a void slime with a black hole and adds it to the experiments
        bh = BlackHole(mass, pull_strength)
        slime = VoidSlime(name, size, void_energy, is_consuming, bh)
        self._register(slime)
        return slime
    
    def __str__(self):
        if not self._experiments:
            return f"Laboratory '{self._lab_name}' has no experiments."
        result = f"Laboratory '{self._lab_name}':\n"
        for slime_id, slime in self._experiments.items():
            result += f"  {type(slime).__name__} | ID: {slime_id} | Name: {slime.name}\n"
        return result
    
    def _explode(self, slime_a, slime_b):
        # destroys both slimes and removes them from the lab
        del self._experiments[slime_a.slime_id]
        del self._experiments[slime_b.slime_id]
        return f"EXPLOSION! {slime_a.name} and {slime_b.name} have been destroyed."

    def _clone(self, slime):
        # creates a copy of the given slime
        if isinstance(slime, JawSlime):
            return JawSlime(slime.name + "-Clone", slime.size, slime.bite_strength, slime.jaw_size, slime.is_aggressive)
        if isinstance(slime, VoidSlime):
            bh = BlackHole(slime.black_hole.mass, slime.black_hole.pull_strength)
            return VoidSlime(slime.name + "-Clone", slime.size, slime.void_energy, slime.is_consuming, bh)
        
    def _replicate(self, slime_a, slime_b):
        import random
        # randomly picks a parent and clones it
        parent = random.choice([slime_a, slime_b])
        child = self._clone(parent)
        self._register(child)
        return f"REPLICATION! {parent.name} replicated. New slime ID: {child.slime_id}."

    def interact(self, id_a, id_b):
        import random
        # check both slimes exist in the lab
        if id_a not in self._experiments:
            print(f"Slime {id_a} not found")
            return
        if id_b not in self._experiments:
            print(f"Slime {id_b} not found")
            return

        slime_a = self._experiments[id_a]
        slime_b = self._experiments[id_b]

        # explosion chance is based on average volatility of both slimes
        explosion_chance = (slime_a.volatility + slime_b.volatility) / 20
        roll = random.random()

        if roll < explosion_chance:
            return self._explode(slime_a, slime_b)
        else:
            return self._replicate(slime_a, slime_b)