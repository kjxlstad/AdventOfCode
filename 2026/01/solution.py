from math import prod
from heapq import nlargest, nsmallest

if __name__ == "__main__":
    ids = [int(line) for line in open("data.in").readlines()]

    # Part 1
    print(prod(nlargest(3, set(ids), ids.count)))

    # Part 2
    print(prod(nsmallest(3, set(ids), ids.count)))
