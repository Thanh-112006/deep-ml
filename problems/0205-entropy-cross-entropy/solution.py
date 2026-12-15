import numpy as np

def entropy_and_cross_entropy(P: list[float], Q: list[float]) -> tuple[float, float]:
    """
    Compute entropy of P and cross-entropy between P and Q.
    
    Args:
        P: True probability distribution
        Q: Predicted probability distribution
    
    Returns:
        Tuple of (entropy H(P), cross-entropy H(P,Q))
    """
    # Your code here
    H_P = -np.sum([pi * np.log(pi) for pi in P if pi > 0])
    H_PQ = 0.0
    for pi, qi in zip(P,Q):
        if pi > 0:
            if qi == 0:
                H_PQ = float('inf')
                break
            H_PQ -= pi * np.log(qi)
    return (H_P, H_PQ)