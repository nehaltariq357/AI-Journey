import numpy as np

# Use NumPy to create n equally spaced numbers including both endpoints.
# Round each result to 6 decimal places and return a Python list.

def generate_equally_spaced_numbers(start, stop, n):
    arr= np.linspace(start,stop,n)
    arr_round = np.round(arr,6)
    return arr_round.tolist()
    
result = generate_equally_spaced_numbers(0,10,5)
print(result) # [0.0, 2.5, 5.0, 7.5, 10.0]  