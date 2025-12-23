# dataprocessing/filtering.py
from scipy.ndimage import gaussian_filter

def gaussian(Z, sigma):
    return gaussian_filter(Z, sigma=sigma)
