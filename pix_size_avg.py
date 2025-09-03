import numpy as np

# This is just where i noted down the lengths and length/pixel for like 5 tries in the ion.py script and averaged them, basically a calculation

l = [7.066, 7.030997, 6.9884353, 7.008948, 7.0485225]
p = [0.008373188, 0.008373187, 0.008373187, 0.008373186, 0.008373187]
c_start = [[389.86273, 862.7946],[388.58893, 861.5208], [389.86273, 862.7946 ], [391.13657, 861.5208], [389.86273, 861.5208]]
c_end = [[621.69836, 51.37003], [622.97217, 55.191498], [619.1507, 60.286785], [620.4245, 56.465317], [622.97217, 52.643852]]
l_avg = np.mean(l)
p_avg = np.mean(p)
print("\nAverage length of lanex strip = ",l_avg)
print("\nAverage pixel size = ",p_avg)
