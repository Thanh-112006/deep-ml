def matrixmul(a:list[list[int|float]],
              b:list[list[int|float]])-> list[list[int|float]]:
    if len(a[0]) != len(b):
        return -1
    res = []
    for i in a:
        temp = []
        for j in range(len(a[0])):
            col_b = [row[j] for row in b]
            temp.append(sum(x*y for x,y in zip(i, col_b)))
        res.append(temp)
    return res
