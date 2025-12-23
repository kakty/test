# dataprocessing/roughness.py
import numpy as np

def Sa(Z):
    return np.mean(np.abs(Z - np.mean(Z)))

def Sq(Z):
    return np.sqrt(np.mean((Z - np.mean(Z))**2))
