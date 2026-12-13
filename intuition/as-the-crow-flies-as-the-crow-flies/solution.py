import math
def distance(a, b):
    # a, b: points as lists, e.g. [0, 0] and [3, 4]
    # return how far apart they are
    distance = sum([(x - y)*(x - y) for x,y in zip(a,b)])
    return math.sqrt(distance)