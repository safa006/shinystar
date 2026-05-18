import json
import os
from database import *

WISHLIST_FILE = "wishlist_data.json"

wishlist = {} # wishlist = {user1 : [product1, product2], user2 : [product1]} ... NOT SPARSE MATRIX
# A dictionary that doesn't wipe out after user logs out, so he/she can access their wishlist after logging in again

# ─── load / save ─────────────────────────────────────────────────────────────

def load_wishlist():

    if os.path.exists(WISHLIST_FILE):
        with open(WISHLIST_FILE, "r") as f:
            return json.load(f)
        
    return {}


def save_wishlist():

    with open(WISHLIST_FILE, "w") as f:
        json.dump(wishlist, f)


wishlist = load_wishlist()


# ─── wishlist functions ───────────────────────────────────────────────────────

def add_to_wishlist(user, product_id):
    product_id = product_exists(product_id)

    if user not in wishlist:
        wishlist[user] = []

    if product_id in wishlist[user]:
        return 
    
    wishlist[user].append(product_id)
    save_wishlist()


def remove_from_wishlist(user):
    if user not in wishlist or wishlist[user] == []:
        return
    
    product_id = product_exists(int(input("  Enter product ID to remove from wishlist: ")))

    if product_id not in wishlist[user]:
        print(f"\n Product not in wishlist")
        return 
    
    wishlist[user].remove(product_id)
    save_wishlist()


def view_wishlist(user):

    if user not in wishlist or wishlist[user] == []:
        print(f"\n  Your wishlist is empty!")
        return
    
    print(f"\n  ===== Wishlist for {user} =====")

    for i, product_id in enumerate(wishlist[user], 1):
        print(f"  {i}. [{product_id}] {products[product_id]}")


def clear_wishlist(user):

    if user not in wishlist or wishlist[user] == []:
        return
    
    wishlist[user].clear()
    save_wishlist()