# """
# Filename: main.py
# Description: 
# Author: 
# AU Username: 
# GitHub Classroom Username: 

# This is my own work as defined by the Adelaide University's Academic Misconduct Policy.
# """
# #milestone1 - demo ---------------------------------------

# from slime import Slime

# class TestSlime(Slime):

#     def _get_numeric_attributes(self):
#         return [self._size]

#     def _get_string_attributes(self):
#         return [self._name]

#     def _get_boolean_attributes(self):
#         return []

#     def describe(self):
#         return f"A basic slime called {self._name}"


# # milestone 1 - testing base slime
# print("\n--- Milestone 1 ONLY ---")

# s1 = TestSlime("Gloop", 3.5)
# print(s1)
# print(s1.describe())

# s1.calculate_power()
# print(f"Power after calculation: {s1.power}")

# s2 = TestSlime("Blobby", 2.0)
# print(s2)

# #milestone 2 - demo ---------------------------------------

# from jaw_slime import JawSlime
# from void_slime import VoidSlime
# from black_hole import BlackHole


# # milestone 1 - testing base slime through JawSlime
# print("\n--- Milestone 1 ---")

# j1 = JawSlime("Chomper", 3.5, 8.0, 4.0, True)
# print(j1)
# j1.calculate_power()
# print(f"Power after calculation: {j1.power}")
# print(j1.describe())

# # milestone 2 - testing JawSlime
# print("\n--- Milestone 2 - JawSlime ---")

# j2 = JawSlime("Gnasher", 2.0, 5.0, 3.0, False)
# print(j2)
# j2.calculate_power()
# print(f"Power after calculation: {j2.power}")
# print(j2.describe())

# # milestone 2 - testing VoidSlime and BlackHole
# print("\n--- Milestone 2 - VoidSlime ---")

# bh = BlackHole(5.0, 3.0)
# print(bh)

# v1 = VoidSlime("Voidus", 4.0, 2.5, True, bh)
# print(v1)
# v1.calculate_power()
# print(f"Power after calculation: {v1.power}")
# print(v1.describe())
# print(f"Fed black hole: {v1.feed_black_hole()}")
# print(f"Total power: {v1.total_power()}")
# print(f"Black hole after feeding: {bh}")

#milestone 3 - demo ---------------------------------------

from jaw_slime import JawSlime
from void_slime import VoidSlime
from black_hole import BlackHole
from laboratory import Laboratory


# milestone 1 - testing base slime through JawSlime
print("--- Milestone 1 ---")

j1 = JawSlime("Chomper", 3.5, 8.0, 4.0, True)
print(j1)
j1.calculate_power()
print(f"Power after calculation: {j1.power}")
print(j1.describe())

# milestone 2 - testing JawSlime
print("\n--- Milestone 2 - JawSlime ---")

j2 = JawSlime("Teether", 2.0, 5.0, 3.0, False)
print(j2)
j2.calculate_power()
print(f"Power after calculation: {j2.power}")
print(j2.describe())

# milestone 2 - testing VoidSlime and BlackHole
print("\n--- Milestone 2 - VoidSlime ---")
    
bh = BlackHole(5.0, 3.0)
print(bh)

v1 = VoidSlime("Voidus", 4.0, 2.5, True, bh)
print(v1)
v1.calculate_power()
print(f"Power after calculation: {v1.power}")
print(v1.describe())
print(f"Fed black hole: {v1.feed_black_hole()}")
print(f"Total power: {v1.total_power()}")
print(f"Black hole after feeding: {bh}")

# milestone 3 - testing the laboratory
print("\n--- Milestone 3 - Laboratory ---")

lab = Laboratory("Jas's Lab")

# create slimes through the lab
s1 = lab.create_jaw_slime("Biter", 3.0, 7.0, 3.5, True)
s2 = lab.create_jaw_slime("Muncher", 2.5, 4.0, 2.0, False)
s3 = lab.create_void_slime("Darkness", 5.0, 3.0, True, 6.0, 4.0)
s4 = lab.create_void_slime("Abyss", 4.5, 2.0, False, 3.0, 2.0)

# show the full catalogue
print(lab)

# calculate power for all slimes
s1.calculate_power()
s2.calculate_power()
s3.calculate_power()
s4.calculate_power()
print(f"Biter power: {s1.power}")
print(f"Muncher power: {s2.power}")
print(f"Darkness power: {s3.power}")
print(f"Abyss power: {s4.power}")

# test interact - could explode or replicate
print("\n--- Interactions ---")
result = lab.interact(s1.slime_id, s2.slime_id)
print(result)
print(lab)

result = lab.interact(s3.slime_id, s4.slime_id)
print(result)
print(lab)