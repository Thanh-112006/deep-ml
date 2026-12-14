import math

def softmax(scores: list[float]) -> list[float]:
    # Your code here
    scalar = [x - max(scores) for x in scores]
    ms = sum([math.exp(x) for x in scalar])
    res = [math.exp(x)/ms for x in scalar]
    return res