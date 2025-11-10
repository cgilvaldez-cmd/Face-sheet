# -*- coding: utf-8 -*-
"""
Created on Sun Nov  9 21:47:38 2025

@author: Carlos Gil
"""

import matplotlib.pyplot as plt
import numpy as np
import matplotlib.image as mpimg

img= mpimg.imread('frame0001.png')

plt.subplot(1, 4, 1)
plt.imshow(img[:, :, 0])
