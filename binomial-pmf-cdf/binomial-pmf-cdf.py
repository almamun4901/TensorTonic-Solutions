import math

def binomial_pmf_cdf(n: int, p: float, k: int) -> dict:
    """
    Returns a dictionary with pmf and cdf.
    """
    # Write code here
    # combination = comb(n,k)
    # pmf = combination * (p ** k) * ((1-p) ** (n-k))
    combination = 1
    cdf = 0.0

    for x in range(k+1):
        pmf = combination * (p**x) * (1 - p)**(n - x)
        cdf += pmf

        combination = combination * (n-x) // (x+1)


    return {
        'pmf': pmf,
        'cdf': cdf
    }
    pass