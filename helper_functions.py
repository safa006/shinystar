# user == row // product == col // rating  == val
# SPARSE MATRIX HELPER FUNCTIONS

# ── Row helpers ──────────────────────────────────────────────────────────

def add_row(sparse_matrix, row):

    if row in sparse_matrix:
        print(f"row '{row}' already exists")
        return
    
    sparse_matrix[row] = {}


def remove_row(sparse_matrix, row):

    if row in sparse_matrix:
        del sparse_matrix[row]

def all_rows(sparse_matrix):

    rows = []
    for row in sparse_matrix:
        rows.append(row)
        
    return rows


def get_row(sparse_matrix, row):

    return sparse_matrix.get(row, {})

# ── Column helpers ───────────────────────────────────────────────────────────

def add_col(sparse_matrix, row, col, val=None):

    sparse_matrix[row][col] = val


def remove_col(sparse_matrix, row, col):

    del sparse_matrix[row][col]


def all_cols(sparse_matrix, row):

    cols = []
    for col in sparse_matrix[row]:
        cols.append(col)
        
    return cols

# ── Value helpers ────────────────────────────────────────────────────────────

def get_val(sparse_matrix, row, col):

    return sparse_matrix.get(row, {}).get(col, None)


def change_val(sparse_matrix, row, col, val):

    sparse_matrix[row][col] = val


def clear_val(sparse_matrix, row, col):

    sparse_matrix[row][col] = None