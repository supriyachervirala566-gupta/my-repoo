def find_iterative(items, goal):
    start, end = 0, len(items) - 1
    while start <= end:
        center = (start + end) // 2
        if items[center] == goal: return center
        start, end = (center + 1, end) if items[center] < goal else (start, center - 1)
    return -1
