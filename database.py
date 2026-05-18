import json
import os
from helper_functions import *

DATA_FILE = "sparse_matrix_data.json"

# dict[product ID] = product name
# List of all products available in the shop
products = {
    1:  "Chuck Taylor All Star Low White",
    2:  "Chuck Taylor All Star Low Black",
    3:  "Chuck Taylor All Star Low Navy",
    4:  "Chuck Taylor All Star Low Red",
    5:  "Chuck Taylor All Star Low Pink",
    6:  "Chuck Taylor All Star Low Grey",
    7:  "Chuck Taylor All Star High Black",
    8:  "Chuck Taylor All Star High White",
    9:  "Chuck Taylor All Star High Red",
    10: "Chuck Taylor All Star High Navy",
    11: "Chuck 70 High Vintage White",
    12: "Chuck 70 Low Parchment",
    13: "Chuck 70 High Black",
    14: "Chuck 70 Low Egret",
    15: "Chuck 70 Plus High Top",
    16: "Run Star Hike White",
    17: "Run Star Hike Black",
    18: "Run Star Legacy CX White",
    19: "Run Star Legacy CX Black",
    20: "Run Star Motion Low",
    21: "One Star Pro Suede Black",
    22: "One Star Pro Suede White",
    23: "One Star Academy Low",
    24: "One Star Ox",
    25: "Lugged 2.0 Platform Black",
    26: "Lugged 2.0 Platform White",
    27: "Lugged 2.0 Platform Pink",
    28: "Platform Chuck Taylor Low",
    29: "Platform Chuck Taylor High",
    30: "Platform Chuck 70",
    31: "Chuck Taylor Kids Low White",
    32: "Chuck Taylor Kids High Black",
    33: "Tyler The Creator Golf Le Fleur",
    34: "Converse x JW Anderson",
    35: "Converse x Comme des Garcons",
    36: "Converse x Stussy Chuck 70",
    37: "Converse x A-COLD-WALL",
    38: "Converse x Rick Owens DRKSHDW",
    39: "Converse Fastbreak Mid",
    40: "Converse BB Jet Low",
    41: "Converse Bag Black",
    42: "Converse Bag White",
    43: "Converse Tote Bag",
    44: "Converse Cap Black",
    45: "Converse Cap White",
    46: "Converse Beanie",
    47: "Converse Socks 3Pack",
    48: "Converse Socks Low Cut",
    49: "Converse Shoelaces White",
    50: "Converse Shoelaces Black",
    51: "Converse Shoelaces Colored",
    52: "Converse Backpack",
    53: "Converse Crossbody Bag",
    54: "Converse Sunglasses",
    55: "Converse Keychain",
    56: "Converse Phone Case",
    57: "Converse Wallet",
    58: "Converse Belt",
    59: "Converse Hoodie Black",
    60: "Converse T-Shirt White",
    61: "Chuck Taylor All Star Low Yellow",
    62: "Chuck Taylor All Star Low Purple",
    63: "Chuck Taylor All Star High Green",
    64: "Chuck Taylor All Star High Orange",
    65: "Chuck 70 High Monochrome Black",
    66: "Chuck 70 Low Monochrome White",
    67: "Run Star Hike Platform Pink",
    68: "Run Star Motion High Black",
    69: "One Star Pro Canvas White",
    70: "One Star Pro Leather Black",
    71: "Converse Hoodie Grey",
    72: "Converse T-Shirt Black",
    73: "Converse Zip Up Jacket",
    74: "Converse Jogger Pants Black",
    75: "Converse Drawstring Bag",
}


def product_exists(pid):       # to check if product ID exists in Products list
    while pid not in products:
        pid = int(input("This ID doesn't exist, try again"))

    return pid

# ─── default data ─────────────────────────────────────────────────────────────

default_sparse_matrix = {
    "shadow_fox42":    { 1:5,  2:4,  3:5,  7:4,  8:3, 11:4, 12:3, 47:5, 49:5, 50:4, 44:3, 45:3, 59:4, 60:5, 55:3},
    "crimson_wolf07":  { 1:4,  2:5,  4:3,  5:4,  6:3,  8:5,  9:4, 47:4, 48:5, 49:3, 50:5, 46:4, 60:3, 72:4, 55:4},
    "neon_drifter88":  {11:5, 12:4, 13:5, 14:4, 15:3, 30:4, 33:5, 35:4, 36:3, 65:5, 66:4, 54:3, 57:4, 52:5, 73:3},
    "pixel_storm33":   {11:4, 12:5, 13:3, 15:5, 30:4, 34:5, 35:4, 36:5, 65:4, 66:5, 54:4, 52:3, 57:5, 73:4, 53:3},
    "iron_specter19":  {11:5, 13:4, 14:5, 15:4, 29:3, 33:4, 34:3, 37:5, 38:4, 65:5, 66:3, 54:5, 57:3, 73:5, 52:4},
    "blaze_runner55":  {16:5, 17:4, 18:5, 19:3, 20:4, 25:5, 26:4, 27:5, 28:4, 29:3, 67:5, 68:4, 43:3, 46:4, 75:5},
    "lunar_byte91":    {16:4, 17:5, 18:4, 20:5, 25:3, 26:5, 27:4, 28:5, 67:4, 68:5, 43:4, 46:3, 75:4, 42:5, 53:3},
    "turbo_glitch74":  {16:5, 18:3, 19:5, 20:4, 26:4, 27:5, 29:4, 30:3, 67:5, 68:3, 43:5, 75:4, 42:3, 46:5, 53:4},
    "void_striker28":  {21:5, 22:4, 23:5, 24:4, 39:5, 40:4, 69:5, 70:3, 44:4, 58:5, 59:4, 72:3, 41:4, 55:5, 56:3},
    "quantum_edge66":  {21:4, 22:5, 23:3, 24:5, 39:4, 40:5, 69:4, 70:5, 44:5, 58:3, 59:5, 72:4, 41:3, 55:4, 56:5},
    "dark_nomad13":    {21:5, 23:4, 24:3, 39:5, 40:4, 69:3, 70:5, 58:4, 59:3, 60:5, 72:5, 41:4, 55:3, 56:4, 57:5},
    "cyber_lynx50":    {33:5, 34:4, 35:5, 36:4, 37:5, 38:4, 11:3, 13:4, 65:5, 52:4, 54:5, 57:3, 73:4, 74:5, 53:3},
    "swift_phantom37": {33:4, 34:5, 35:3, 36:5, 37:4, 38:5, 15:4, 30:3, 66:4, 52:5, 54:4, 57:5, 73:3, 74:4, 75:5},
    "echo_vortex81":   {33:5, 35:4, 36:3, 37:5, 38:4, 34:3, 13:5, 29:4, 65:3, 54:5, 57:4, 52:3, 74:5, 73:4, 53:5},
    "storm_cipher22":  {59:5, 60:4, 71:5, 72:4, 73:3, 74:5, 41:4, 42:3, 43:5, 44:4, 45:5, 46:3, 47:4, 52:5, 75:4},
    "alpha_ghost69":   {59:4, 60:5, 71:4, 72:5, 73:5, 74:4, 41:5, 43:4, 45:3, 46:5, 48:4, 49:3, 53:5, 75:4, 55:3},
    "nova_renegade04": {59:3, 71:5, 72:4, 73:5, 74:3, 60:4, 42:5, 43:3, 44:5, 46:4, 47:5, 50:4, 52:3, 75:5, 58:4},
    "frost_vector48":  {31:5, 32:4,  1:5,  2:3,  8:4, 47:5, 48:4, 49:5, 50:3, 55:5, 41:4, 43:3, 44:4, 45:5, 60:3},
    "hex_wanderer17":  {31:4, 32:5,  1:3,  3:4,  7:5, 47:4, 48:3, 49:4, 50:5, 55:4, 42:5, 43:4, 45:3, 46:4, 75:5},
}

# ─── load from file or use defaults ───────────────────────────────────────────

def load_sparse_matrix():             # copy latest data from json file

    if os.path.exists(DATA_FILE):

        with open(DATA_FILE, "r") as f:
            data = json.load(f)
            return {user: {int(pid): rating for pid, rating in ratings.items()}
                    for user, ratings in data.items()}
        
    else:
        # if file doesn't exist, return default sparse matrix
        return default_sparse_matrix


def save_sparse_matrix():             # save updated data to json file
    
    with open(DATA_FILE, "w") as f:
        json.dump(sparse_matrix, f)


sparse_matrix = load_sparse_matrix()

# ─── compute user vector's length ─────────────────────────────────────────────

import math

user_norms = {}

def recompute_norm(user):
    row_data = get_row(sparse_matrix, user)

    user_norms[user] = math.sqrt(
        sum(r ** 2 for r in row_data.values() if r is not None)
    )

# norms for all existing users on load
for u in all_rows(sparse_matrix):
    recompute_norm(u)

# ─── update function ──────────────────────────────────────────────────────────

def update_sparse_matrix(user, product_id, rating):

    # Update or insert a rating for the user in the sparse matrix and save.
    if user not in all_rows(sparse_matrix):
        add_row(sparse_matrix, user)
    
    add_col(sparse_matrix, user, product_id, rating)

    save_sparse_matrix()
    recompute_norm(user)