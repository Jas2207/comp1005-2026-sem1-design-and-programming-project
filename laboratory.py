from jaw_slime import JawSlime
from void_slime import VoidSlime
from black_hole import BlackHole


class Laboratory:
    """A laboratory that stores and manages slime experiments."""

    def __init__(self, lab_name):
        """Initialise the laboratory with an empty experiments dictionary."""
        
        # sets the lab name using the setter
        self.lab_name = lab_name
        
        # dictionary to store all slime experiments
        # key = slime ID
        # value = slime object
        self._experiments = {}
    
    @property
    def lab_name(self):
        """Return the lab name."""
        
        # returns the private lab name variable
        return self._lab_name
 
    @lab_name.setter
    def lab_name(self, value):
        
        # checks if the lab name is a string
        if not isinstance(value, str):
            print("Lab name must be a string")
            
            # if invalid, set a default name
            value = "Unknown Lab"
        
        # stores the lab name in a private variable
        self._lab_name = value

    @property
    def experiments(self):
        """Return the experiments dictionary."""
        
        # returns all experiments in the lab
        return self._experiments

    def _register(self, slime):
        # adds a slime object into the experiments dictionary
        # slime ID is used as the key
        self._experiments[slime.slime_id] = slime

    def create_jaw_slime(self, name, size, bite_strength, jaw_size, is_aggressive):
        # creates a new JawSlime object
        slime = JawSlime(name, size, bite_strength, jaw_size, is_aggressive)
        
        # adds the slime into the laboratory
        self._register(slime)
        
        # returns the created slime
        return slime
    
    def create_void_slime(self, name, size, void_energy, is_consuming, mass, pull_strength):
        # creates a BlackHole object first
        bh = BlackHole(mass, pull_strength)
        
        # creates a VoidSlime object using the black hole
        slime = VoidSlime(name, size, void_energy, is_consuming, bh)
        
        # adds the slime into the laboratory
        self._register(slime)
        
        # returns the created slime
        return slime
    
    def __str__(self):
        
        # checks if there are no experiments in the lab
        if not self._experiments:
            return f"Laboratory '{self._lab_name}' has no experiments."
        
        # starting string for displaying the laboratory
        result = f"Laboratory '{self._lab_name}':\n"
        
        # loops through every slime in the experiments dictionary
        for slime_id, slime in self._experiments.items():
            
            # adds slime information to the result string
            result += f"  {type(slime).__name__} | ID: {slime_id} | Name: {slime.name}\n"
        
        # returns the final formatted string
        return result
    
    def _explode(self, slime_a, slime_b):
        # removes slime_a from the experiments dictionary
        del self._experiments[slime_a.slime_id]
        
        # removes slime_b from the experiments dictionary
        del self._experiments[slime_b.slime_id]
        
        # returns an explosion message
        return f"EXPLOSION! {slime_a.name} and {slime_b.name} have been destroyed."

    def _clone(self, slime):
        # creates a copy of a slime
        
        # checks if the slime is a JawSlime
        if isinstance(slime, JawSlime):
            
            # creates and returns a cloned JawSlime
            return JawSlime(
                slime.name + "-Clone",
                slime.size,
                slime.bite_strength,
                slime.jaw_size,
                slime.is_aggressive
            )
        
        # checks if the slime is a VoidSlime
        if isinstance(slime, VoidSlime):
            
            # creates a copy of the slime's black hole
            bh = BlackHole(slime.black_hole.mass, slime.black_hole.pull_strength)
            
            # creates and returns a cloned VoidSlime
            return VoidSlime(
                slime.name + "-Clone",
                slime.size,
                slime.void_energy,
                slime.is_consuming,
                bh
            )
        
    def _replicate(self, slime_a, slime_b):
        import random
        
        # randomly chooses one of the two slimes
        parent = random.choice([slime_a, slime_b])
        
        # creates a clone of the chosen slime
        child = self._clone(parent)
        
        # adds the cloned slime into the lab
        self._register(child)
        
        # returns a replication message
        return f"REPLICATION! {parent.name} replicated. New slime ID: {child.slime_id}."

    def interact(self, id_a, id_b):
        import random
        
        # checks if slime A exists in the laboratory
        if id_a not in self._experiments:
            print(f"Slime {id_a} not found")
            return

        # checks if slime B exists in the laboratory
        if id_b not in self._experiments:
            print(f"Slime {id_b} not found")
            return

        # gets slime A object from the dictionary
        slime_a = self._experiments[id_a]
        
        # gets slime B object from the dictionary
        slime_b = self._experiments[id_b]

        # calculates the chance of explosion
        # volatility values are added together and divided by 20
        explosion_chance = (slime_a.volatility + slime_b.volatility) / 20
        
        # generates a random decimal number between 0 and 1
        roll = random.random()

        # if the random number is smaller than the explosion chance
        if roll < explosion_chance:
            
            # both slimes explode
            return self._explode(slime_a, slime_b)
        
        else:
            # otherwise one slime replicates
            return self._replicate(slime_a, slime_b)