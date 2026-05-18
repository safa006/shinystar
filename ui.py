from pywebio import start_server
from pywebio.input  import input as pw_input, select, actions, radio
from pywebio.output import (put_text, put_markdown, put_table, clear,
                            put_success, put_warning, put_error,
                            put_html, put_row, use_scope, put_scope,
                            toast, put_info)

import database
import trending_now
import wishlist
import cart
import main
import helper_functions

# convenience aliases so we can call the module-level dicts directly
from database        import sparse_matrix, products
from helper_functions import all_rows, add_row, get_row


# ═══════════════════════════════════════════════════════════════════════════════
#  HELPERS
# ═══════════════════════════════════════════════════════════════════════════════

def fmt_product(pid):                    # formats a product as a readable string
    return f"[{pid:>2}] {products[pid]}"


def products_table():
    rows = [["ID", "Product Name"]]

    for pid, name in products.items():
        rows.append([str(pid), name])

    put_table(rows)                      # formats the products into a table


def ask_valid_product_id(prompt="Enter product ID (1–75):"):

    # Keep asking until the user enters a valid product ID.
    while True:
        try:
            pid = int(pw_input(prompt, type="number"))

            if pid in products:
                return pid
            
            put_warning(f"ID {pid} doesn't exist. Please try a number from the list above.")

        except Exception:
            put_warning("Please enter a number.")


# ═══════════════════════════════════════════════════════════════════════════════
#  LOGIN
# ═══════════════════════════════════════════════════════════════════════════════

def do_login():
    put_markdown("### 👤 Login")

    returning = radio(                  # Ask if user already has an account
        "Have you visited before?",
        options=[("Yes — I have an account", "y"), ("No — create one for me", "n")]
    )
    username = pw_input("Enter your username:").strip()

    if returning == "y":                # Existing user login

        if username not in all_rows(sparse_matrix):
            put_info(f"Username '{username}' not found — creating a new profile for you.")
            add_row(sparse_matrix, username)
            database.save_sparse_matrix()

        else:
            put_success(f"Welcome back, {username}! 👋")

    else:                               # New account creation
        while username in all_rows(sparse_matrix):
            put_warning("That username is already taken — please choose another.")
            username = pw_input("Choose a different username:").strip()

        add_row(sparse_matrix, username)
        database.save_sparse_matrix()
        put_success(f"Welcome, {username}! Account created. 🎉")

    return username


# ═══════════════════════════════════════════════════════════════════════════════
#  TRENDING
# ═══════════════════════════════════════════════════════════════════════════════

def show_trending():
    put_markdown("### 🔥 Trending Now")

    trending = trending_now.get_trending_products()
    rows = [["#", "Product"]]

    for i, pid in enumerate(trending, 1):
        rows.append([str(i), products[pid]])

    put_table(rows)                  # formats the trending products into a table


# ═══════════════════════════════════════════════════════════════════════════════
#  MENU ACTIONS
# ═══════════════════════════════════════════════════════════════════════════════

def action_view_products():
    put_markdown("#### 🛍 Available Products")
    products_table()                 # displays all products


def action_add_to_wishlist(username):
    put_markdown("#### ➕ Add to Wishlist")

    products_table()
    pid = ask_valid_product_id("Enter the product ID to add to your wishlist:")

    wishlist.add_to_wishlist(username, pid)
    put_success(f"'{products[pid]}' added to your wishlist!")


def action_remove_from_wishlist(username):
    put_markdown("#### ➖ Remove from Wishlist")

    user_wishlist = wishlist.wishlist.get(username, [])
    if not user_wishlist:
        put_info("Your wishlist is empty!")
        return
    
    action_view_wishlist(username)

    pid = ask_valid_product_id("Enter the product ID to remove:")
    if pid not in user_wishlist:
        put_warning("That product isn't in your wishlist.")
        return
    
    wishlist.wishlist[username].remove(pid)
    wishlist.save_wishlist()
    put_success(f"'{products[pid]}' removed from wishlist.")


def action_view_wishlist(username):
    put_markdown("#### 💛 Your Wishlist")

    user_wishlist = wishlist.wishlist.get(username, [])
    if not user_wishlist:
        put_info("Your wishlist is empty!")
        return
    
    rows = [["#", "ID", "Product"]]
    for i, pid in enumerate(user_wishlist, 1):
        rows.append([str(i), str(pid), products[pid]])
    put_table(rows)                  # formats the wishlist products into a table


def action_clear_wishlist(username):
    wishlist.clear_wishlist(username)
    put_success("Wishlist cleared.")


def action_add_to_cart():
    put_markdown("#### 🛒 Add to Cart")

    products_table()
    pid = ask_valid_product_id("Enter the product ID to add to your cart:")

    cart.add_to_cart(pid)
    put_success(f"'{products[pid]}' added to cart!")


def action_remove_from_cart():
    put_markdown("#### 🗑 Remove from Cart")

    if not cart.cart:
        put_info("Your cart is empty!")
        return
    
    action_view_cart()

    pid = ask_valid_product_id("Enter the product ID to remove:")
    if pid not in cart.cart:
        put_warning("That product isn't in your cart.")
        return
    
    del cart.cart[pid]
    put_success(f"'{products[pid]}' removed from cart.")


def action_view_cart():
    put_markdown("#### 🛒 Your Cart")

    if not cart.cart:
        put_info("Your cart is empty!")
        return
    
    rows = [["ID", "Product", "Qty"]]
    for pid, info in cart.cart.items():
        rows.append([str(pid), products[pid], str(info["qty"])])
    put_table(rows)


def action_checkout(username):
    put_markdown("#### 💳 Checkout")
    if not cart.cart:
        put_info("Your cart is empty — nothing to buy!")
        return

    action_view_cart()

    confirm = radio(
        "Confirm purchase?",
        options=[("Yes, buy now!", "y"), ("No, go back", "n")]
    )
    if confirm != "y":
        put_info("Purchase cancelled.")
        return

    put_markdown("##### Rate your purchases (optional)")

    for pid in list(cart.cart.keys()):
        rating_str = radio(
            f"Rate '{products[pid]}':",
            options=["1 ⭐", "2 ⭐⭐", "3 ⭐⭐⭐", "4 ⭐⭐⭐⭐", "5 ⭐⭐⭐⭐⭐", "Skip"],
        )

        if rating_str == "Skip":
            database.update_sparse_matrix(username, pid, None)
        else:
            rating = int(rating_str[0])
            database.update_sparse_matrix(username, pid, rating)

    cart.cart.clear()
    put_success("✓ Purchase complete! Thank you for shopping at Converse. 👟")


def action_recommendations(username):
    put_markdown("#### 🤖 Recommended for You")

    if get_row(sparse_matrix, username) == {}:
        put_info("No recommendations yet — start buying products!")
        return
    
    recs = main.recommend(username)
    if not recs:
        put_info("Not enough data for recommendations yet.")
        return
    
    rows = [["ID", "Product"]]
    for pid, _ in recs:
        rows.append([str(pid), products[pid]])
    put_table(rows)


# ═══════════════════════════════════════════════════════════════════════════════
#  MAIN APP
# ═══════════════════════════════════════════════════════════════════════════════

MENU_OPTIONS = [
    ("1. View Products",        "1"),
    ("2. Add to Wishlist",      "2"),
    ("3. Remove from Wishlist", "3"),
    ("4. View Wishlist",        "4"),
    ("5. Clear Wishlist",       "5"),
    ("6. Add to Cart",          "6"),
    ("7. Remove from Cart",     "7"),
    ("8. View Cart",            "8"),
    ("9. Checkout",             "9"),
    ("10. Recommendations",    "10"),
    ("0. Log out",              "0"),
]

def web_main_app():
    clear()
    put_html("<h1>👟 Converse Store</h1>")
    put_html("<hr>")

    username = do_login()

    put_html("<hr>")
    show_trending()
    put_html("<hr>")

    while True:
        put_markdown(f"**Logged in as:** `{username}`")
        choice = select("What would you like to do?", MENU_OPTIONS)

        put_html("<hr>")

        if choice == "0":
            cart.cart.clear()
            put_success("Goodbye! Thanks for visiting Converse Store. 👋")
            break
        elif choice == "1":
            action_view_products()
        elif choice == "2":
            action_add_to_wishlist(username)
        elif choice == "3":
            action_remove_from_wishlist(username)
        elif choice == "4":
            action_view_wishlist(username)
        elif choice == "5":
            action_clear_wishlist(username)
        elif choice == "6":
            action_add_to_cart()
        elif choice == "7":
            action_remove_from_cart()
        elif choice == "8":
            action_view_cart()
        elif choice == "9":
            action_checkout(username)
        elif choice == "10":
            action_recommendations(username)

        put_html("<hr>")


if __name__ == "__main__":
    start_server(web_main_app, port=8080, debug=True)