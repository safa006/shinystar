from database import *
from trending_now import *
from wishlist import *
from cart import *
from helper_functions import *
import time
import heapq


def show_products():
    print("\n  Available Products:\n")

    for pid, name in products.items():
        print(f"  [{pid:>2}] {name}")


def login():

    ans = input("Have you ever visited our website before? (y/n): ").strip().lower()

    if ans == "y":
        username = input("Enter your username: ").strip()

        if username not in all_rows(sparse_matrix):
            print(f"  Username '{username}' not found. Creating a new profile for you.")
            add_row(sparse_matrix, username)
            save_sparse_matrix()

        else:
            print(f"  Welcome Back, {username}!")

    else:
        username = input("Enter a username: ").strip()

        while username in all_rows(sparse_matrix):
            username = input("  Username already taken — please choose another: ").strip()

        add_row(sparse_matrix, username)
        save_sparse_matrix()
        print(f"  Welcome, {username}! Your account has been created.")

    return username


def sparse_cosine(u1, u2):
    items1 = get_row(sparse_matrix, u1)  # {item: rating} for u1
    items2 = get_row(sparse_matrix, u2)  # {item: rating} for u2

    # iterate over smaller set for efficiency
    if len(items1) > len(items2):
        items1, items2 = items2, items1

    # dot product for user vectors
    dot = sum(v * (items2.get(k, 0)) for k, v in items1.items() if v is not None and items2.get(k) is not None)

    norm1 = user_norms[u1]
    norm2 = user_norms[u2]

    if norm1 == 0 or norm2 == 0:
        return 0.0

    return dot / (norm1 * norm2)


def top_k_neighbors(target_user, k=5):
    heap = []

    for u in all_rows(sparse_matrix):
        if u == target_user:
            continue

        sim = sparse_cosine(target_user, u)

        if len(heap) < k:
            heapq.heappush(heap, (sim, u))
        else:
            heapq.heappushpop(heap, (sim, u))
    
    return sorted(heap, key=lambda x: x[0], reverse=True)


def recommend(target_user, k_neighbors=5):
    neighbors = top_k_neighbors(target_user, k_neighbors)
    recommended = {}
    
    target_items = set(all_cols(sparse_matrix, target_user))
    
    for sim, neighbor in neighbors:
        for item in all_cols(sparse_matrix, neighbor):

            if item not in target_items:
                rating = get_val(sparse_matrix, neighbor, item)

                if rating is not None:
                    recommended[item] = recommended.get(item, 0) + sim * rating
    
    return sorted(recommended.items(), key=lambda x: x[1], reverse=True)[:10]


def show_recommendations(target_user):
    if get_row(sparse_matrix, target_user) == {}:
        print("\n  No recommendations yet — start buying products!")
        return
    
    recommendations = recommend(target_user)
    print(f"\n  Recommended for you:")

    for product, score in recommendations:
        print(f"  [{product:>2}] {products[product]}") 

    time.sleep(1)


def print_menu():
    print("\n  What do you want to do?")
    print("  1. View Products")
    print("  --- Wishlist ---")
    print("  2. Add to Wishlist")
    print("  3. Remove from Wishlist")
    print("  4. View Wishlist")
    print("  5. Clear Wishlist")
    print("  --- Shopping Cart ---")
    print("  6. Add to Cart")
    print("  7. Remove from Cart")
    print("  8. View Cart")
    print("  9. Checkout")
    print("  --- Recommend ---")
    print("  10. Show Recommendations")
    print("  ---")
    print("  0. Log out")


def main():
    print("===== Welcome to Converse Store =====")

    user = login()

    display_trending()
    time.sleep(1)

    actions = {
        "1":  lambda: show_products(),
        "2":  lambda: (show_products(), add_to_wishlist(user, int(input("  Enter product ID to add to wishlist: ")))),
        "3":  lambda: (view_wishlist(user), remove_from_wishlist(user)),
        "4":  lambda: view_wishlist(user),
        "5":  lambda: (clear_wishlist(user), print("  Wishlist cleared.")),
        "6":  lambda: (show_products(), add_to_cart(int(input("  Enter product ID to add to cart: ")))),
        "7":  lambda: (view_cart(), remove_from_cart()),
        "8":  lambda: view_cart(),
        "9":  lambda: checkout(user),
        "10": lambda: show_recommendations(user),
    }


    while True:
        print_menu()
        choice = input("\n  Enter choice: ").strip()

        if choice == "0":

            cart.clear()
            print("\n  Goodbye! Thanks for visiting Converse Store.")
            break

        elif choice in actions:

            while True:
                try:
                    actions[choice]()
                    break
                except ValueError:
                    print("\n  Please enter an integer between 1 and 75 (inclusive) ")
                    time.sleep(1)

        else:
            print("  Invalid choice. Please try again.")

        time.sleep(1)


if __name__ == "__main__":
    main()