from database import *

def show_ratings(product_id, sparse_matrix): 
    total = 0
    count = 0

    for user in all_rows(sparse_matrix): 
        val = get_val(sparse_matrix, user, product_id)

        if val is not None:
            total += val
            count += 1

    if count != 0:
        return round(total/count, 2) # average rating for the product ID
    else:
        return 0
    

def get_trending_products():
    product_scores = []

    for product_id in products:

        score=show_ratings(product_id, sparse_matrix)
        product_scores.append((product_id, score))

    product_scores.sort(key=lambda x: x[1], reverse=True)      # sort highest scores first

    return [id for id, _ in product_scores[:5]]


def display_trending():
    trending = get_trending_products()

    print("\n Trending Now:\n")

    for i, id in enumerate(trending, 1):
        print(f"{i}. {products[id]}")