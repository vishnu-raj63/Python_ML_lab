import random 
import matplotlib.pyplot as plt

n=100
x=list(range(n))
y=[ random.randrange(6000000000,9999999999) for i in  range (n)]
plt.scatter(x,y)
plt.show()