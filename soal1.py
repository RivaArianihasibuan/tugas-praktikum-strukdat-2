#binary_tree_audit.py

"""
Program Binary Tree - Sistem Audit Distribusi "CEPAT SAMPAI"
Tugas Praktikum Struktur Data Pertemuan 12
"""

class Node:
    """Kelas Node untuk Binary Tree"""
    def __init__(self, data):
        self.data = data
        self.left = None
        self.right = None


class BinaryTree:
    """Kelas Binary Tree untuk sistem audit gudang"""
    
    def __init__(self):
        self.root = None
    
    def insert_manual(self):
        """
        Membangun pohon secara manual sesuai skenario:
        - A adalah Root
        - A memiliki anak kiri B dan anak kanan C
        - B memiliki anak kiri D dan anak kanan E
        - C memiliki anak kanan F (anak kiri kosong)
        """
        
        self.root = Node('A')
        
       
        self.root.left = Node('B')      # Anak kiri A
        self.root.right = Node('C')     # Anak kanan A
        
        
        self.root.left.left = Node('D')     # Anak kiri B
        self.root.left.right = Node('E')    # Anak kanan B
        

        self.root.right.left = None         # Anak kiri C (kosong)
        self.root.right.right = Node('F')   # Anak kanan C
    
    def traverse_preorder(self, node=None, result=None):
        """
        Traversal Pre-Order: Kunjungi node utama terlebih dahulu,
        kemudian anak kiri, baru anak kanan.
        Urutan: Root -> Left -> Right
        """
        if result is None:
            result = []
        
        if node is not None:
            result.append(node.data)           # Kunjungi root terlebih dahulu
            self.traverse_preorder(node.left, result)   # Rekursi ke anak kiri
            self.traverse_preorder(node.right, result)  # Rekursi ke anak kanan
        
        return result
    
    def traverse_inorder(self, node=None, result=None):
        """
        Traversal In-Order: Kunjungi dari anak kiri, lalu root, baru anak kanan.
        Urutan: Left -> Root -> Right
        """
        if result is None:
            result = []
        
        if node is not None:
            self.traverse_inorder(node.left, result)    # Rekursi ke anak kiri
            result.append(node.data)           # Kunjungi root di tengah
            self.traverse_inorder(node.right, result)   # Rekursi ke anak kanan
        
        return result
    
    def traverse_postorder(self, node=None, result=None):
        """
        Traversal Post-Order: Kunjungi semua cabang terlebih dahulu,
        kemudian kembali ke root.
        Urutan: Left -> Right -> Root
        """
        if result is None:
            result = []
        
        if node is not None:
            self.traverse_postorder(node.left, result)   # Rekursi ke anak kiri
            self.traverse_postorder(node.right, result)  # Rekursi ke anak kanan
            result.append(node.data)           # Kunjungi root paling akhir
        
        return result
    
    def get_leaf_nodes(self, node=None, result=None):
        """
        Menampilkan daftar semua Leaf Nodes.
        Leaf Node adalah node yang tidak memiliki anak kiri maupun anak kanan.
        """
        if result is None:
            result = []
        
        if node is not None:
            # Jika node tidak memiliki anak kiri dan anak kanan, maka termasuk leaf
            if node.left is None and node.right is None:
                result.append(node.data)
            else:
                # Jika bukan leaf, lanjutkan pencarian ke anak-anaknya
                self.get_leaf_nodes(node.left, result)
                self.get_leaf_nodes(node.right, result)
        
        return result
    
    def print_tree_structure(self):
        """Menampilkan struktur pohon untuk visualisasi"""
        print("\nSTRUKTUR POHON:")
        print("        A")
        print("       / \\")
        print("      B   C")
        print("     / \\   \\")
        print("    D   E   F")
        print()


def main():
    """Fungsi utama untuk menjalankan program"""
    
    print("=" * 40)
    print('SISTEM AUDIT DISTRIBUSI "CEPAT SAMPAI"')
    print("=" * 40)
    
    
    tree = BinaryTree()
    

    print("[INFO] Membangun Struktur Gudang...")
    tree.insert_manual()
    print("[INFO] Struktur berhasil dibuat.")
    

    tree.print_tree_structure()
    
   
    preorder_result = tree.traverse_preorder(tree.root)
    inorder_result = tree.traverse_inorder(tree.root)
    postorder_result = tree.traverse_postorder(tree.root)
    leaf_nodes = tree.get_leaf_nodes(tree.root)
    
    
    print("HASIL AUDIT:")
    print(f"1. Pre-Order  : {' - '.join(preorder_result)}")
    print(f"2. In-Order   : {' - '.join(inorder_result)}")
    print(f"3. Post-Order : {' - '.join(postorder_result)}")
    print(f"[DATA] Gudang Ujung (Leaf Nodes): {', '.join(leaf_nodes)}")
    
    print("=" * 40)
    print("Audit Selesai!")
    print("=" * 40)


if __name__ == "__main__":
    main()


