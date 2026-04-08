import matplotlib.pyplot as plt
import numpy as np
a = ["a","b","c","d","e","f","g"]
b = np.random.randint(100,200,7)
plt.subplots( figsize=(7,8) )
plt.bar(a,b)
plt.xlabel("name")
plt.ylabel("value")
plt.title("my firse graph")
plt.show()