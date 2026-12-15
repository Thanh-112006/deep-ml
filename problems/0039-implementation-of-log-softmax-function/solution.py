import numpy as np

def log_softmax(scores: np.ndarray) -> np.ndarray:
    # Your code here
    scalar = [x - max(scores) for x in scores]
    ms = sum([np.exp(x) for x in scalar])
    res = [np.exp(x)/ms for x in scalar]
    return np.log(res)