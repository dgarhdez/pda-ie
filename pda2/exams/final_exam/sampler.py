import sys

import numpy as np

distrib_name = sys.argv[1]
n_samples = int(sys.argv[2])
seed = int(sys.argv[3])


def sample(distrib_name, n_samples, seed):
    np.random.seed(seed)

    if distrib_name == "normal":
        arr = np.random.normal(0, 1, size=n_samples)
    elif distrib_name == "uniform":
        arr = np.random.uniform(0, 1, size=n_samples)
    elif distrib_name == "randint":
        arr = np.random.randint(1, 101, size=n_samples)
    else:
        raise ValueError('Use "norma", "uniform", or "randint"')

    print(arr[:5])
    print(np.mean(arr))
    print(np.std(arr))


sample(distrib_name, n_samples, seed)
