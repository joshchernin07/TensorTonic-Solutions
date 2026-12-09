from collections import Counter
import numpy as np
import math

def mean_median_mode(x: list) -> dict:
    """
    Returns a dictionary with mean, median, and mode.
    """
    # Write code here
    x_new = sorted(x)
    n = len(x)
    median = x_new[n // 2] if n % 2 != 0 else (x_new[n // 2 - 1] + x_new[n // 2]) / 2
    mean = 0
    for i in x:
        mean +=i
    mean = mean/len(x)
    count = Counter(x)
    mode = count.most_common()[0][0]
    lis = {"mean": mean, "median": median, "mode": mode}
    return lis
    
        