import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    mean = 0
    for i in x:
        mean +=i
    mean=mean/len(x)
    s = 0
    for i in x:
        s+=((i-mean)**2)
    s=(s)*(1/(len(x)-1))
    s2 = s**0.5
    new = {"variance": s, "standard_deviation": s2}
    return new
    