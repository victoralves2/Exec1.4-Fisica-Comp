import numpy as np 
import matplotlib.pyplot as plt 
import math

data_set = np.loadtxt(r"C:\Users\victo\OneDrive\Documentos\coding\python\Física computacional\Exercício 1.4\dados.txt")
data_x = data_set[:,0]
data_y = data_set[:,1]

g = 9.81
D = 0.065
vt = math.sqrt(g/D)
y0 = 2
y1 = y0 - (g/2 * data_x**2)
y2 = y0 - (vt**2/g)*np.log( np.cosh(g/vt*data_x ) )
                           
plt.plot(data_x, data_y, marker = '.', ls='')
plt.plot(data_x, y1)
plt.plot(data_x, y2, 'r')
plt.xlabel('Tempo(s)',fontsize=12)
plt.ylabel('Altura(m)',fontsize=12)

