from database import *

# cart structure: { product_id: {"qty": int, "rating": int or None} } ... NOT SPARSE MATRIX 
# Nested dictionary that only exists while user is logged in and wipes out once user logs out
cart = {}   


def add_to_cart(product_id, quantity=1):
    product_id = product_exists(product_id)

    if product_id in cart:
        cart[product_id]["qty"] += quantity
    else:
        cart[product_id] = {"qty": quantity, "rating": None}


def remove_from_cart():
    if not cart:        # cart empty
        return
    
    product_id = product_exists(int(input("  Enter product ID to remove from cart: ")))

    if product_id not in cart:
        print(f"\n Product not in cart")
        return 
    
    del cart[product_id]


def view_cart():
    if not cart:        # cart empty
        print("\n  Your cart is empty!")
        return
    
    print(f"\n  ===== Your Cart =====")
    
    for pid, info in cart.items():
        name = products.get(pid, f"Product {pid}")
        print(f"  [{pid}] {name} x {info['qty']} qty")


def checkout(user):

    if not cart:        # cart empty
        print("\n  Your cart is empty, nothing to buy!")
        return

    confirm = input("\n  Confirm purchase? (y/n): ").strip().lower()
    if confirm != "y":
        print("  Purchase cancelled.")
        return

    print("\n  Rate your purchases (1-5) — press Enter to skip:")

    for pid in cart:

        while True:
            raw = input(f"  Rate {products[pid]}: ").strip()

            if raw == "":
                update_sparse_matrix(user, pid, None)
                break

            if raw.isdigit() and 1 <= int(raw) <= 5:
                update_sparse_matrix(user, pid, int(raw))
                break

            print("    Please enter a number between 1 and 5, or press Enter to skip.")

    cart.clear()
    print("\n  ✓ Purchase complete! Thank you for shopping at Converse.\n")