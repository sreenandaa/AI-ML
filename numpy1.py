import numpy as np

reading = np.array([120,125,130,118,122,135,140,138,
145,150,148,152,149,147,143,140,
138,136,132,128,126,124,122,120])

reading = reading.reshape(6,4)
print(reading)
print(f"\nshape = {reading.shape}")
print()
print(f"Second row = {reading[1]}")
print()
print(f"Last column = {reading[:,-1]}")
print()
reading = reading.ravel()
print(f"Maximum value = {max(reading)}")
print(f"Minimum value = {min(reading)}")
print(f"Total = {sum(reading)}")
print()
print(reading)
print()
print(reading[reading>140])