def distance(a, b):
    squared_sum = 0
    for i in range(len(a)):
        squared_sum += (a[i] - b[i])**2
    return (squared_sum)**0.5
