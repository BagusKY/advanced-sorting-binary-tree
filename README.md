# 🚀 Advanced Sorting & Binary Tree

> Implementasi algoritma sorting tingkat lanjut dan struktur data binary tree berbasis Python dengan fokus pada efisiensi memori, stabilitas sorting, rekursi, manipulasi pointer, serta optimasi kompleksitas algoritma.

---

# 📚 Deskripsi Proyek

Project ini merupakan implementasi tugas Mata Kuliah Struktur Data yang mencakup:

* Advanced Merge Sort
* Linked List Merge Sort
* Quick Sort Optimization
* Expression Tree
* Max Heap
* In-Place HeapSort
* Complete Binary Tree Validation

Seluruh algoritma diimplementasikan secara manual tanpa menggunakan:

* `list.sort()`
* `sorted()`
* `heapq`
* library sorting eksternal

Tujuan utama project ini adalah memahami cara kerja internal algoritma dan struktur data secara mendalam, khususnya:

* efisiensi memori,
* kompleksitas waktu,
* rekursi,
* pointer manipulation,
* dan optimasi worst-case.

---

# ✨ Fitur Utama

## 🔹 Advanced Merge Sort (Array)

* Virtual Sublists
* Single Temporary Array
* Stable Sorting
* Memory Efficient
* Recursive Divide & Conquer

### Keunggulan

✅ Tidak menggunakan slicing array
✅ Hanya menggunakan satu `tmpArray`
✅ Kompleksitas stabil `O(n log n)`
✅ Cocok untuk data besar dan embedded system

---

## 🔹 Linked List Merge Sort

* Fast-Slow Pointer Splitting
* Dummy Node Merge
* Tail Reference Optimization
* Stable Linked List Sorting

### Keunggulan

✅ Tidak membuat node baru sembarangan
✅ Pointer manipulation murni
✅ Sangat cocok untuk singly linked list
✅ Space complexity rendah

---

## 🔹 Advanced Quick Sort

* Median-of-Three Pivot
* Depth Limiter
* Automatic Merge Sort Fallback
* Worst-Case Prevention

### Keunggulan

✅ Mengurangi risiko `O(n²)`
✅ Partition lebih seimbang
✅ Rekursi lebih aman
✅ Robust terhadap data descending

---

## 🔹 Expression Tree Engine

* Recursive Expression Parser
* Binary Expression Tree
* Postorder Evaluation
* Arithmetic Computation

### Contoh Ekspresi

```text id="ik4p8h"
((8*5)+(9/(7-4)))
```

### Struktur Tree

```text id="t8q7sn"
            +
          /   \
         *     /
        / \   / \
       8   5 9   -
                / \
               7   4
```

---

## 🔹 Max Heap & HeapSort

* In-Place Max Heap
* Bottom-Up Heapify
* Sift-Down Operation
* Ascending HeapSort

### Keunggulan

✅ Tidak menggunakan array tambahan
✅ Kompleksitas `O(n log n)`
✅ Memory efficient
✅ Cocok untuk sistem dengan RAM terbatas

---

## 🔹 Complete Binary Tree Validator

* Array Index Mapping Validation
* Heap Structure Validation
* Null Gap Detection

---

# 🧠 Konsep Struktur Data yang Digunakan

Project ini mengimplementasikan berbagai konsep penting:

| Konsep                  | Implementasi             |
| ----------------------- | ------------------------ |
| Divide and Conquer      | Merge Sort & Quick Sort  |
| Rekursi                 | Tree Traversal & Sorting |
| Pointer Manipulation    | Linked List Merge        |
| Complete Binary Tree    | Heap                     |
| Heap Property           | Max Heap                 |
| Stable Sorting          | Merge Sort               |
| In-Place Algorithm      | HeapSort                 |
| Worst-Case Optimization | Quick Sort               |

---

# 📂 Struktur Project

```text id="m7i4a7"
advanced-sorting-binary-tree/
│
├── README.md
│
├── advanced_sorter.py
├── expr_heap_sorter.py
├── list_node.py
│
├── analisis_sorting.md
├── analisis_binary_tree.md
│
└── requirements.txt
```

---

# ⚙️ Teknologi yang Digunakan

| Teknologi    | Keterangan                  |
| ------------ | --------------------------- |
| Python 3     | Bahasa Pemrograman Utama    |
| OOP          | Object-Oriented Programming |
| Recursion    | Recursive Algorithm         |
| Deque        | Efficient Token Queue       |
| Type Hinting | Static Type Support         |

---

# 🛠️ Cara Menjalankan Project

## 1. Clone Repository

```bash
git clone <repository-url>
```

---

## 2. Masuk ke Folder Project

```bash
cd advanced-sorting-binary-tree
```

---

## 3. Jalankan Program

### Advanced Sorting

```bash
python advanced_sorter.py
```

---

### Expression Tree & HeapSort

```bash
python expr_heap_sorter.py
```

---

# 📌 Contoh Output

## Merge Sort

```text id="u3ebhm"
Before : [45, 12, 89, 33, 21]
After  : [12, 21, 33, 45, 89]
```

---

## Linked List Merge Sort

```text id="h3v1cf"
Before : 40 -> 10 -> 70 -> 20 -> None
After  : 10 -> 20 -> 40 -> 70 -> None
```

---

## HeapSort

```text id="s5klxt"
Before : [40, 8, 5, 9, 3]
After  : [3, 5, 8, 9, 40]
```

---

# 📊 Analisis Kompleksitas

## Sorting Algorithms

| Algoritma  | Best       | Average    | Worst      | Space    |
| ---------- | ---------- | ---------- | ---------- | -------- |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n)     |
| Quick Sort | O(n log n) | O(n log n) | O(n²)      | O(log n) |
| HeapSort   | O(n log n) | O(n log n) | O(n log n) | O(1)     |

---

## Binary Tree & Heap

| Operasi               | Kompleksitas |
| --------------------- | ------------ |
| Build Expression Tree | O(n)         |
| Evaluate Tree         | O(n)         |
| Build Max Heap        | O(n)         |
| Sift-Down             | O(log n)     |
| HeapSort              | O(n log n)   |

---

# 🔍 Fokus Optimasi pada Project

## ✅ Efisiensi Memori

* Single tmpArray
* In-place HeapSort
* Pointer-based Linked List Merge

---

## ✅ Stabilitas Sorting

* Stable Merge Sort
* Stable Linked List Merge

---

## ✅ Worst-Case Handling

* Median-of-Three Pivot
* Depth Limiter
* Automatic Fallback Merge Sort

---

## ✅ Struktur Data Tingkat Lanjut

* Binary Tree
* Heap
* Linked List
* Recursive Parsing

---

# 📖 Penjelasan File Utama

## `advanced_sorter.py`

Berisi implementasi:

* Merge Sort Array
* Linked List Merge Sort
* Quick Sort Optimization

---

## `expr_heap_sorter.py`

Berisi implementasi:

* Expression Tree
* Tree Evaluation
* HeapSort
* Heap Validation

---

## `list_node.py`

Berisi:

* Struktur node linked list
* Utility linked list
* Visualization linked list

---

## `analisis_sorting.md`

Berisi:

* analisis algoritma sorting,
* kompleksitas,
* worst-case,
* dan optimasi algoritma.

---

## `analisis_binary_tree.md`

Berisi:

* analisis binary tree,
* expression tree,
* heap,
* heapsort,
* dan decision tree.

---

# 🎯 Tujuan Pembelajaran

Melalui project ini dipelajari:

* Implementasi algoritma tanpa built-in function
* Analisis kompleksitas waktu dan ruang
* Rekursi pada tree dan sorting
* Manipulasi pointer linked list
* Heap operation dan heap property
* Optimasi algoritma terhadap worst-case

---

# 🧪 Pengujian

Project telah diuji pada:

* array integer,
* linked list integer,
* expression tree arithmetic,
* max heap operation,
* dan in-place heapsort.

---

# 🔒 Batasan Implementasi

Project mengikuti beberapa batasan penting:

❌ Tidak menggunakan `sorted()`
❌ Tidak menggunakan `list.sort()`
❌ Tidak menggunakan `heapq`
❌ Tidak menggunakan library eksternal
❌ Tidak menggunakan slicing untuk merge sort

---

# 👨‍💻 Author

**BagusKY**
Mahasiswa — Mata Kuliah Struktur Data

---

# 📜 Lisensi

Project ini dibuat untuk keperluan pembelajaran dan akademik.

---

# ⭐ Penutup

Project ini menunjukkan implementasi nyata berbagai algoritma dan struktur data tingkat lanjut dengan fokus pada:

* efisiensi,
* optimasi,
* rekursi,
* dan pemahaman fundamental algoritma.

Selain menghasilkan output yang benar, project ini juga menekankan bagaimana algoritma bekerja secara internal dan bagaimana trade-off memori serta kompleksitas mempengaruhi performa sistem secara keseluruhan.
