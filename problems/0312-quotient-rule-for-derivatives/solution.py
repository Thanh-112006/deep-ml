import numpy as np

def quotient_rule_derivative(g_coeffs: list, h_coeffs: list, x: float) -> float:
    """
    Compute the derivative of f(x) = g(x)/h(x) at point x using the quotient rule.
    
    Args:
        g_coeffs: Coefficients of numerator polynomial in descending order
        h_coeffs: Coefficients of denominator polynomial in descending order
        x: Point at which to evaluate the derivative
        
    Returns:
        The derivative value f'(x)
    """
    # Your code here
    def evaluate(a: list, x):
        n = len(a)
        res = 0
        for i in range(n):
            res += a[n-i-1] * x**i
        return res 
    def derivative(a:list, x):
        n = len(a)
        res = 0
        for i in range(n-1):
            res += a[i] * (n-1-i) * x**(n-2-i)
        return res
    g = evaluate(g_coeffs, x)
    h = evaluate(h_coeffs, x)

    gd = derivative(g_coeffs, x)
    hd = derivative(h_coeffs, x)

    return (gd*h - g*hd) / (h**2)







