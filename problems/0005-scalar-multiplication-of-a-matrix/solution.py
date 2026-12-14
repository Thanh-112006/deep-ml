def scalar_multiply(matrix: list[list[int|float]], scalar: int|float) -> list[list[int|float]]:
    # Your code here
    res = []
    for child in matrix:
        temp = [x*scalar for x in child]
        res.append(temp)
    return res