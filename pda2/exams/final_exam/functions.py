import numpy as np


def min_max_scale(arr):
    return (arr - np.min(arr)) / (np.max(arr) - np.min(arr))


def dani():
    return "hello"


print(dani())

if __name__ == "__main__":
    arr = np.array([10, 20, 30, 40, 50])
    print(f"original: {arr}")
    print(f"scaled minmax: {min_max_scale(arr)}")
