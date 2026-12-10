import numpy as np

def sample_var_std(x: list) -> dict:
    """
    Returns a dictionary with variance and standard_deviation.
    """
    # Write code here
    x = np.asarray(x, dtype=float)

    mean = np.mean(x)
    centered = x - mean

    squared = centered ** 2
    total = sum(squared)
    sampleVariance = total / (x.size -1)
    standardDev = np.sqrt(sampleVariance)

    return {
        "variance": sampleVariance,
        'standard_deviation': standardDev
    }
    
    pass