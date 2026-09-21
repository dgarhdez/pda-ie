import numpy as np
import requests


def dot_product(arr1, arr2):
    return arr1 @ arr2


def get_pokemon_info(pokemon_name):
    # Define the base URL and endpoint
    base_url = "https://pokeapi.co/api/v2"
    endpoint = f"/pokemon/{pokemon_name}"
    url = base_url + endpoint

    # Make the GET request
    return requests.get(url).json()


if __name__ == "__main__":  # when you execute
    # if true it means you're executing the script
    print("script executed")
    print(__name__)
    print(dot_product(np.array([1, 2]), np.array([2, 3])))
    # if false it means you're importing the content
else:  # when you import
    print(__name__)
    print("script imported")
