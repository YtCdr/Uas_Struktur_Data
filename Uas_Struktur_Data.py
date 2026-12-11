from collections import deque

# 1. Queue (FIFO) - Antrean Remidi
class QueueNode:
    def __init__(self, data): # ini adalah constructor, dia akan jalan ketika object barunnya di buat
        self.data = data # untuk menyimpan
        self.next = None

class LinkedQueue:
    def __init__(self):
        self.front = None # saat baru di buat data depan dan belakang kosong``
        self.rear = None

    def enqueue(self, data):
        node = QueueNode(data)
        if not self.front:  # Periksa apakah antrean kosong
            self.front = node
            self.rear = node
        else:
            self.rear.next = node
            self.rear = node

    def dequeue(self):
        if not self.front:
            return None
        data = self.front.data
        self.front = self.front.next
        if not self.front:
            self.rear = None
        return data

    def display(self):
        curr = self.front
        while curr:
            print(curr.data, end=" -> ")
            curr = curr.next
        print("None")

# 2. Stack (LIFO) - Fitur Undo
class StackNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedStack:
    def __init__(self):
        self.top = None

    def is_empty(self): # ngecek kalau stacknya kos
        return self.top is None

    def push(self, data):
        node = StackNode(data)
        node.next = self.top
        self.top = node

    def pop(self):
        if not self.top:
            return None
        data = self.top.data
        self.top = self.top.next
        return data

# 3. Linked List - Riwayat Aktivitas Sistem
class LogNode:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedListLog:
    def __init__(self):
        self.head = None

    def tambah(self, teks):
        node = LogNode(teks)
        if not self.head:
            self.head = node
        else:
            curr = self.head
            while curr.next:
                curr = curr.next
            curr.next = node

    def tampilkan(self):
        curr, no = self.head, 1
        while curr:
            print(f"{no}. {curr.data}")
            curr = curr.next
            no += 1

# 4. Tree BST - Peringkat Nilai Otomatis
class TreeNode:
    def __init__(self, nama, nilai):
        self.nama = nama
        self.nilai = nilai
        self.left = None
        self.right = None

def insert_bst(root, nama, nilai):
    if not root:
        return TreeNode(nama, nilai)
    if nilai < root.nilai:
        root.left = insert_bst(root.left, nama, nilai)
    else:
        root.right = insert_bst(root.right, nama, nilai)
    return root

def tampil_bst(node):
    if node:
        tampil_bst(node.right)
        print(f"- {node.nama:<10} : {node.nilai}")
        tampil_bst(node.left)

# 5. Graph BFS - Peta Prasyarat Mata Kuliah
graph_matkul = {
    "Bahasa Inggris": ["Bahasa Inggris"],
    "Struktur Data": ["Struktur Data"],
    "PBO Teori": ["Teori Pbo"],
    "Teori Pbo": [],
    "PBO Praktikum": ["Praktikum Pbo"],
    "Praktikum Pbo": [],
    "Basis Data": ["Basis Data"],
    "Pemrograman Web": ["Pemrograman Web"],
    "AI": ["AI"]
}

def bfs(graph, start):
    visited, queue, result = {start}, deque([start]), []
    while queue:
        node = queue.popleft()
        result.append(node)
        for neighbor in graph[node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return result

# DATA UTAMA (MAP, SET, STACK, QUEUE, LINKED LIST)
mahasiswa = {  # Untuk Map
    "001": {"nama": "Jio", "nilai": 85},
    "002": {"nama": "Cdr", "nilai": 90},
    "003": {"nama": "Candra", "nilai": 75},
    "004": {"nama": "Fany", "nilai": 95},
    "005": {"nama": "Rio", "nilai": 80}
}
set_nim = set(mahasiswa.keys())  # Untuk Set
stack_undo = LinkedStack()       # Untuk Stack LIFO (menggunakan Class)
queue_remidi = LinkedQueue()     # Untuk Queue FIFO
log = LinkedListLog()            # Untuk Linked List

# MENU UTAMA
log.tambah("Sistem dimulai")
while True:
    print("\n| Sistem Nilai Mahasiswa |")
    print("| 1. Lihat & Cari Data  |")  # dipakai untuk Map
    print("| 2. Tambah Data        |")  # dipakai untuk Set, Map, Stack
    print("| 3. Undo Tambah        |")  # dipakai untuk Stack
    print("| 4. Antrean Remidi     |")  # dipakai untuk Queue
    print("| 5. Peringkat Nilai    |")  # dipakai untuk Tree BST (Binary Search Tree)
    print("| 6. Prasyarat Matkul   |")  # dipakai untuk Graph BFS
    print("| 7. Riwayat Aktivitas  |")  # dipakai untuk Linked List
    print("| 0. Keluar             |")
    pilih = input("| Pilih (0-7): ").strip()

    if pilih == "1":
        for nim, m in mahasiswa.items():
            print(f"{nim} | {m['nama']:<8} | {m['nilai']}")
        cari = input("Cari NIM (Enter skip): ").strip()
        if cari:
            print("Hasil:", mahasiswa.get(cari, "Tidak Ditemukan"))

    elif pilih == "2":
        nim = input("NIM   : ").strip()
        if nim in set_nim:
            print("Gagal! NIM sudah ada (Set).")
            continue
        nama = input("Nama  : ").strip()
        nilai = int(input("Nilai : "))
        mahasiswa[nim] = {"nama": nama, "nilai": nilai}
        set_nim.add(nim)
        stack_undo.push(nim)
        log.tambah(f"Tambah {nama} ({nim})")
        print("Berhasil ditambahkan!")

    elif pilih == "3":
        if stack_undo.is_empty():
            print("Tidak ada data untuk di-Undo.")
            continue
        nim = stack_undo.pop()
        nama = mahasiswa.pop(nim)["nama"]
        set_nim.remove(nim)
        log.tambah(f"Undo tambah {nama} ({nim})")
        print(f"Berhasil Undo: {nama} dihapus.")

    elif pilih == "4":
        print("1. Daftar (Enqueue) | 2. Proses (Dequeue) | 3. Lihat")
        sub = input("Pilih: ").strip()
        if sub == "1":
            nim = input("NIM: ").strip()
            if nim in mahasiswa:
                queue_remidi.enqueue(nim)
                log.tambah(f"Antre remidi: {nim}")
                print("Berhasil masuk antrean!")
            else:
                print("NIM tidak ditemukan.")
        elif sub == "2":
            nim = queue_remidi.dequeue()
            if nim and nim in mahasiswa:
                mahasiswa[nim]["nilai"] = int(input(f"Nilai baru {mahasiswa[nim]['nama']}: "))
                log.tambah(f"Remidi selesai: {nim}")
            else:
                print("Antrean kosong.")
        elif sub == "3":
            queue_remidi.display()

    elif pilih == "5":
        root = None
        for m in mahasiswa.values():
            root = insert_bst(root, m["nama"], m["nilai"])
        tampil_bst(root)

    elif pilih == "6":
        print("Matkul:", ", ".join(graph_matkul.keys()))
        awal = input("Matkul awal: ").strip()
        if awal in graph_matkul:
            print("Alur lanjutan:", " -> ".join(bfs(graph_matkul, awal)))
            log.tambah(f"Cek prasyarat: {awal}")
        else:
            print("Matkul tidak ditemukan.")

    elif pilih == "7":
        log.tampilkan()

    elif pilih == "0":
        break