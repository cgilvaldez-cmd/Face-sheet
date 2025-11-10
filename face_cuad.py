# -*- coding: utf-8 -*-
"""
Created on Sun Nov  9 20:51:43 2025

@author: Carlos Gil
"""

import matplotlib.pyplot as plt
import numpy as np
import matplotlib.image as mpimg

image_path= 'frame0001.png'
img= mpimg.imread(image_path)


print(type(img))
print(img.shape)

p1 = (39, 83)
p2 = (39 + 23, 83)
p3 = (39 + 23, 83 + 23)
p4 = (39, 83 + 23)

fig, ax = plt.subplots(1)
ax.imshow(img)

ax.plot([p1[0], p2[0]], [p1[1], p2[1]])
ax.plot([p2[0], p3[0]], [p2[1], p3[1]])
ax.plot([p3[0], p4[0]], [p3[1], p4[1]])
ax.plot([p4[0], p1[0]], [p4[1], p1[1]])

ax.axis('on') 
plt.imshow(img)
plt.show()


