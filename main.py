"""
Nama: Farrel Abda Aghazka
NIM: 25110500003
Tools yang dipakai: Pycharm
"""

from bst import BST
from count_avl import AVLTreeWithCount


def compare_trees(dataset, label):
    # Instansiasi objek
    bst = BST()
    avl = AVLTreeWithCount()

    # Bangun tree
    bst.insert_all(dataset)
    avl.insert_all(dataset)

    # Ukur height
    bst_height = bst.get_height()
    avl_height = avl.get_total_height()

    # Hitung komparasi
    bst_comps = []
    avl_comps = []

    for key in dataset:
        bst_comps.append((bst.count_comparisons(key), key))
        avl_comps.append((avl.count_comparisons(key), key))

    # Agregasi
    if dataset:
        bst_avg = sum(c for c, k in bst_comps) / len(dataset)
        avl_avg = sum(c for c, k in avl_comps) / len(dataset)
        bst_worst = max(bst_comps, key=lambda item: item[0])
        avl_worst = max(avl_comps, key=lambda item: item[0])
    else:
        return

    print(f"============================================")
    print(f"Dataset: {label}")
    print(f"Jumlah data: {len(dataset)}")
    print(f"============================================")
    print(f"HEIGHT:")
    print(f"  BST: {bst_height}")
    print(f"  AVL: {avl_height}")
    print(f"COMPARISON COUNT (rata-rata search):")
    print(f"  BST: rata-rata {bst_avg:.2f} comparisons")
    print(f"  AVL: rata-rata {avl_avg:.2f} comparisons")
    print(f"COMPARISON COUNT (worst case):")
    print(f"  BST: {bst_worst[0]} comparisons (untuk cari key {bst_worst[1]})")
    print(f"  AVL: {avl_worst[0]} comparisons (untuk cari key {avl_worst[1]})")
    print(f"============================================\n")


if __name__ == "__main__":
    # RANDOM ORDER
    dataset_random = [45, 12, 78, 34, 89, 23, 56, 90, 1, 67, 38, 100]
    compare_trees(dataset_random, "Random order")

    # WORST CASE BST (Ascending)
    dataset_worst = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12]
    compare_trees(dataset_worst, "Worst case BST")

    # NEAR-SORTED
    dataset_near_sorted = [10, 20, 30, 40, 50, 1000, 60, 70, 80, 90]
    compare_trees(dataset_near_sorted, "Near-sorted")

    # CUSTOM (Zig-Zag)
    dataset_custom = [50, 10, 90, 20, 80, 30, 70, 40, 60]
    compare_trees(dataset_custom, "Dataset custom (Zig-Zag)")