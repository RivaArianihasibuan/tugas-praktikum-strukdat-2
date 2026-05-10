#binary_search_tree_catalog

"""
Program Binary Search Tree (BST) - Sistem Katalog Perpustakaan "ILMU TERANG"
Tugas Praktikum Struktur Data Pertemuan 12
"""

class Node:
    """Kelas Node untuk Binary Search Tree"""
    def __init__(self, id_buku, judul):
        self.id_buku = id_buku
        self.judul = judul
        self.left = None
        self.right = None


class BinarySearchTree:
    """Kelas Binary Search Tree untuk sistem katalog perpustakaan"""
    
    def __init__(self):
        self.root = None
    
    def insert(self, id_buku, judul):
        """
        Menambahkan buku baru ke dalam BST sesuai aturan:
        ID yang lebih kecil dari parent -> cabang kiri
        ID yang lebih besar dari parent -> cabang kanan
        """
        if self.root is None:
            self.root = Node(id_buku, judul)
            print(f"[INSERT] Berhasil memasukkan: ID {id_buku} - {judul}")
        else:
            self._insert_recursive(self.root, id_buku, judul)
    
    def _insert_recursive(self, node, id_buku, judul):
        """Fungsi helper untuk insert secara rekursif"""
        if id_buku < node.id_buku:
            # ID lebih kecil, masuk ke cabang kiri
            if node.left is None:
                node.left = Node(id_buku, judul)
                print(f"[INSERT] Berhasil memasukkan: ID {id_buku} - {judul}")
            else:
                self._insert_recursive(node.left, id_buku, judul)
        elif id_buku > node.id_buku:
            # ID lebih besar, masuk ke cabang kanan
            if node.right is None:
                node.right = Node(id_buku, judul)
                print(f"[INSERT] Berhasil memasukkan: ID {id_buku} - {judul}")
            else:
                self._insert_recursive(node.right, id_buku, judul)
        else:
            # ID sudah ada (duplikasi)
            print(f"[WARNING] Buku dengan ID {id_buku} sudah ada di katalog!")
    
    def search(self, id_buku):
        """
        Mencari buku berdasarkan ID.
        Mengembalikan tuple (found: bool, judul: str atau None)
        """
        return self._search_recursive(self.root, id_buku)
    
    def _search_recursive(self, node, id_buku):
        """Fungsi helper untuk search secara rekursif"""
        if node is None:
            return False, None
        
        if id_buku == node.id_buku:
            return True, node.judul
        elif id_buku < node.id_buku:
            # Cari di cabang kiri
            return self._search_recursive(node.left, id_buku)
        else:
            # Cari di cabang kanan
            return self._search_recursive(node.right, id_buku)
    
    def traversal_inorder(self, node=None, result=None):
        """
        Traversal In-Order: Left -> Root -> Right
        Menampilkan koleksi buku dari ID terkecil ke terbesar
        """
        if result is None:
            result = []
        
        if node is not None:
            self.traversal_inorder(node.left, result)      # Kunjungi cabang kiri
            result.append((node.id_buku, node.judul))      # Kunjungi root
            self.traversal_inorder(node.right, result)     # Kunjungi cabang kanan
        
        return result
    
    def get_min(self):
        """
        Mencari buku dengan ID terkecil.
        Node paling kiri dalam BST memiliki nilai terkecil.
        Mengembalikan tuple (id_buku, judul) atau (None, None) jika tree kosong
        """
        if self.root is None:
            return None, None
        
        current = self.root
        while current.left is not None:
            current = current.left
        
        return current.id_buku, current.judul
    
    def get_max(self):
        """
        Mencari buku dengan ID terbesar.
        Node paling kanan dalam BST memiliki nilai terbesar.
        Mengembalikan tuple (id_buku, judul) atau (None, None) jika tree kosong
        """
        if self.root is None:
            return None, None
        
        current = self.root
        while current.right is not None:
            current = current.right
        
        return current.id_buku, current.judul
    
    def height(self, node=None):
        """
        Menghitung tinggi (height) dari tree.
        Height adalah jumlah edge dari root ke leaf node yang paling jauh.
        Tree dengan hanya root memiliki height 0.
        """
        # Set node ke root jika None (hanya di pemanggilan pertama)
        if node is None:
            return self._height_recursive(self.root)
        else:
            return self._height_recursive(node)
    
    def _height_recursive(self, node):
        """Fungsi helper untuk menghitung height secara rekursif"""
        if node is None:
            return -1  # Tree kosong memiliki height -1
        
        left_height = self._height_recursive(node.left)
        right_height = self._height_recursive(node.right)
        
        # Height node = 1 + max(height anak kiri, height anak kanan)
        return 1 + max(left_height, right_height)
    
    def print_tree_stats(self):
        """Menampilkan informasi statistik tree"""
        print("\nStatistik Tree:")
        print(f"Total Nodes: {self._count_nodes(self.root)}")
        print(f"Height: {self.height()}")
        min_id, min_judul = self.get_min()
        max_id, max_judul = self.get_max()
        print(f"ID Min: {min_id}, ID Max: {max_id}\n")
    
    def _count_nodes(self, node):
        """Fungsi helper untuk menghitung jumlah node"""
        if node is None:
            return 0
        return 1 + self._count_nodes(node.left) + self._count_nodes(node.right)


def main():
    """Fungsi utama untuk menjalankan program"""
    
    print("=" * 50)
    print('SISTEM KATALOG PERPUSTAKAAN "ILMU TERANG"')
    print("=" * 50)
    
    
    katalog = BinarySearchTree()
    
    
    print("\n[TAHAP 1] Memasukkan Data Buku ke Katalog...")
    print("-" * 50)
    
    buku_list = [
        (50, "Dasar Pemrograman"),
        (30, "Struktur Data"),
        (70, "Kecerdasan Buatan"),
        (20, "Matematika Diskrit"),
        (40, "Basis Data"),
        (60, "Jaringan Komputer"),
        (80, "Sistem Operasi")
    ]
    
    for id_buku, judul in buku_list:
        katalog.insert(id_buku, judul)
    

    print("\n[TAHAP 2] Cek Koleksi (In-Order Traversal)...")
    print("-" * 50)
    print("[INFO] Koleksi Buku (In-Order Traversal):")
    
    koleksi = katalog.traversal_inorder(katalog.root)
    for idx, (id_buku, judul) in enumerate(koleksi, 1):
        print(f"{idx}. {id_buku} - {judul}")
    
   
    print("\n[TAHAP 3] Pencarian Buku...")
    print("-" * 50)
    
   
    search_id = 60
    found, judul = katalog.search(search_id)
    if found:
        print(f"[SEARCH] Mencari ID {search_id}... Ditemukan! Judul: {judul}")
    else:
        print(f"[SEARCH] Mencari ID {search_id}... Data tidak ditemukan.")
    
    
    search_id = 100
    found, judul = katalog.search(search_id)
    if found:
        print(f"[SEARCH] Mencari ID {search_id}... Ditemukan! Judul: {judul}")
    else:
        print(f"[SEARCH] Mencari ID {search_id}... Data tidak ditemukan.")
    
   
    print("\n[TAHAP 4] Statistik Katalog...")
    print("-" * 50)
    
    min_id, min_judul = katalog.get_min()
    max_id, max_judul = katalog.get_max()
    
    print(f"[STATISTIK] ID Terkecil: {min_id}")
    print(f"[STATISTIK] ID Terbesar: {max_id}")
    
   
    print("\n[TAHAP 5] Analisis Struktur Tree...")
    print("-" * 50)
    
    tree_height = katalog.height()
    print(f"[INFO] Tinggi (Height) Tree: {tree_height}")
    
   
    print("\n[VISUALISASI] Struktur BST:")
    _print_tree_visual(katalog.root)
    
    print("\n" + "=" * 50)
    print("Simulasi Selesai!")
    print("=" * 50)


def _print_tree_visual(node, level=0, prefix="Root: "):
    """Fungsi helper untuk visualisasi tree (opsional, untuk pemahaman lebih baik)"""
    if node is not None:
        print(" " * (level * 4) + prefix + f"({node.id_buku}) {node.judul}")
        if node.left is not None or node.right is not None:
            if node.left:
                _print_tree_visual(node.left, level + 1, "L--- ")
            else:
                print(" " * ((level + 1) * 4) + "L--- None")
            
            if node.right:
                _print_tree_visual(node.right, level + 1, "R--- ")
            else:
                print(" " * ((level + 1) * 4) + "R--- None")


if __name__ == "__main__":
    main()
