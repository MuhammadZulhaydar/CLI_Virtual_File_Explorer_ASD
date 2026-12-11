import random

from bst import FolderBST
from class_node import NODE_FILE, FSNode

ITEM_COUNT = 1000
DEFAULT_SEED = 42


def run_bst_experiment(n=ITEM_COUNT, seed=DEFAULT_SEED):
    print(f"=== EKSPERIMEN 1: BST Sequential vs Random ({n} Item) ===")

    names_sorted = [f"file_{i:04d}.txt" for i in range(n)]
    names_random = list(names_sorted)
    random.Random(seed).shuffle(names_random)

    for label, names in (("Sequential", names_sorted), ("Random    ", names_random)):
        bst = FolderBST()
        for node_id, name in enumerate(names):
            bst.insert(FSNode(node_id, name, NODE_FILE, size=100))
        height = bst.get_height()
        insert_visits = bst.visited_count

        bst.reset_metrics()
        for name in names:
            bst.search(name)
        search_visits = bst.visited_count

        print(
            f"[{label}] Tinggi BST: {height} | Total Kunjungan Insert: {insert_visits}"
            f" | Total Kunjungan Search: {search_visits}"
        )


if __name__ == "__main__":
    run_bst_experiment()

