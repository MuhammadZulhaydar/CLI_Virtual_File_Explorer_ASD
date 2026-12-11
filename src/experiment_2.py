# BAGIAN ZAIDAN ALFAIZ

import random

from btree import SizeBTree
from class_node import NODE_FILE, FSNode

FILE_COUNT = 100000
ORDERS = (3, 16, 128)
MIN_FILE_SIZE = 10
MAX_FILE_SIZE = 1000000
SEARCH_RANGE_FRACTION = (0.2, 0.4)
DEFAULT_SEED = 42

def build_btree(order, sizes):
    btree = SizeBTree(order=order)
    for node_id, size in enumerate(sizes):
        btree.insert(FSNode(node_id, f"doc_{node_id}.bin", NODE_FILE, size=size))
    return btree


def run_btree_experiment(n=FILE_COUNT, seed=DEFAULT_SEED):
    low = int(MAX_FILE_SIZE * SEARCH_RANGE_FRACTION[0])
    high = int(MAX_FILE_SIZE * SEARCH_RANGE_FRACTION[1])
    print(f"=== EKSPERIMEN 2: btree range search {low}..{high} ({n} file) ===")

    rng = random.Random(seed)
    sizes = [rng.randint(MIN_FILE_SIZE, MAX_FILE_SIZE) for _ in range(n)]

    for order in ORDERS:
        btree = build_btree(order, sizes)
        found = btree.range_search(low, high)
        print(
            f"[Order {order:3d}] file ditemukan: {len(found)} | "
            f"Node btree dikunjungi: {btree.visited_nodes}"
        )


if __name__ == "__main__":
    run_btree_experiment()
