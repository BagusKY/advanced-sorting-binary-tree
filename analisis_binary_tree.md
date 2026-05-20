````md
# =========================================================
# ANALISIS BINARY TREE, HEAP, DAN HEAPSORT
# =========================================================

## Mata Kuliah
Struktur Data

## Topik
Expression Tree, Binary Tree Traversal,
Max Heap, In-Place HeapSort,
dan Decision Tree Analysis.

## Bahasa Pemrograman
Python 3

---

# DAFTAR ISI

1. Pendahuluan
2. Analisis Expression Tree
3. Analisis Traversal Tree
4. Analisis Rekursi pada Binary Tree
5. Analisis Heap dan Array Mapping
6. Analisis Sift-Down
7. Analisis In-Place HeapSort
8. Complete Binary Tree Validation
9. Decision Tree dan Null Link
10. Analisis Kompleksitas
11. Kesimpulan

---

# 1. PENDAHULUAN

Binary Tree merupakan salah satu struktur data
hierarkis paling penting dalam ilmu komputer.

Struktur ini digunakan pada:
- compiler,
- database indexing,
- expression parser,
- priority queue,
- operating system scheduler,
- AI decision tree,
- dan machine learning.

Pada proyek ini dilakukan implementasi:
- Expression Tree Builder,
- Expression Evaluator,
- Max Heap,
- In-Place HeapSort,
- dan Complete Binary Tree Validator.

Fokus utama implementasi:
- efisiensi memori,
- rekursi,
- manipulasi indeks array,
- dan optimasi heap operation.

Seluruh implementasi dilakukan tanpa:
- heapq,
- list.sort(),
- sorted(),
- library eksternal.

Tujuannya adalah memahami mekanisme internal
struktur tree dan heap secara mendalam.

---

# 2. ANALISIS EXPRESSION TREE

## 2.1 Konsep Expression Tree

Expression Tree adalah binary tree yang digunakan
untuk merepresentasikan ekspresi matematika.

Pada struktur ini:
- operand menjadi leaf node,
- operator menjadi internal node.

Contoh ekspresi:

```text id="l83mhi"
((8*5)+(9/(7-4)))
````

Representasi tree:

```text id="pld00e"
            +
          /   \
         *     /
        / \   / \
       8   5 9   -
                / \
               7   4
```

---

## 2.2 Keuntungan Expression Tree

Expression Tree memiliki beberapa keuntungan:

1. Struktur ekspresi menjadi jelas.
2. Prioritas operator otomatis terwakili.
3. Mempermudah evaluasi rekursif.
4. Cocok untuk compiler dan parser.

---

## 2.3 Pembangunan Tree Menggunakan Rekursi

Pada implementasi:
fungsi `_build_tree()` bekerja secara rekursif.

Pola rekursi:

```text id="6g3sk5"
( -> left subtree -> operator -> right subtree -> )
```

Ketika token berupa:

* '(' → mulai subtree baru
* operator → root subtree
* angka → leaf node
* ')' → subtree selesai

Pendekatan ini sangat cocok untuk ekspresi
fully-parenthesized.

---

## 2.4 Penggunaan Queue / Deque

Token disimpan dalam:

```python id="b4s8of"
deque()
```

Keuntungan:

* operasi pop dari depan O(1),
* efisien untuk parser token sequential,
* mengurangi overhead shifting list.

---

# 3. ANALISIS TRAVERSAL TREE

## 3.1 Jenis Traversal

Binary tree memiliki tiga traversal utama:

1. Preorder
2. Inorder
3. Postorder

---

## 3.2 Mengapa Postorder Menghasilkan Postfix

Postorder traversal:

```text id="w9w9q6"
left -> right -> root
```

Contoh:

```text id="t8sj87"
8 5 * 9 7 4 - / +
```

Traversal ini otomatis menghasilkan:
Postfix Notation.

Karena:
operator diproses setelah operand selesai.

---

## 3.3 Mengapa Inorder Membutuhkan Kurung

Inorder traversal:

```text id="7mztu3"
left -> root -> right
```

Hasil:

```text id="24u9oh"
8 * 5 + 9 / 7 - 4
```

Masalah:
prioritas operasi menjadi ambigu.

Karena itu:
inorder membutuhkan penanganan kurung eksplisit.

---

# 4. ANALISIS REKURSI PADA BINARY TREE

## 4.1 Rekursi pada _build_tree()

Fungsi rekursif:

* memanggil subtree kiri,
* memanggil subtree kanan,
* lalu kembali ke parent.

Pendekatan rekursif:
lebih natural untuk struktur tree.

---

## 4.2 Kedalaman Stack Rekursi

Jika tinggi tree = h

Maka:
maksimum stack rekursi:

O(h)

Karena:
setiap level tree menghasilkan satu frame rekursi.

---

## 4.3 Risiko Rekursi Dalam

Jika tree sangat tidak seimbang:

```text id="n2rxj2"
1
 \
  2
   \
    3
     \
      4
```

Maka:
kedalaman rekursi mendekati O(n).

Hal ini dapat menyebabkan:

* stack overflow,
* memory overhead,
* performa buruk.

---

# 5. ANALISIS HEAP DAN ARRAY MAPPING

## 5.1 Konsep Heap

Heap adalah complete binary tree
dengan properti khusus.

Pada max heap:
parent selalu lebih besar
atau sama dengan child.

---

## 5.2 Mengapa Heap Cocok Dipetakan ke Array

Heap memenuhi properti:

Complete Binary Tree.

Artinya:
setiap level terisi penuh dari kiri ke kanan.

Karena itu:
heap dapat direpresentasikan menggunakan array
tanpa pointer node.

---

## 5.3 Rumus Mapping Array

Untuk index i:

Parent:

parent=(i-1)\div 2

Left Child:

left=2i+1

Right Child:

right=2i+2

---

## 5.4 Mengapa Rumus Hanya Valid pada Complete Tree

Jika tree memiliki "lubang":

```text
index:
0 1 2 4
```

Maka:
mapping child-parent menjadi tidak valid.

Karena itu:
heap wajib mempertahankan properti
complete binary tree.

---

# 6. ANALISIS SIFT-DOWN

## 6.1 Fungsi Sift-Down

Sift-down digunakan untuk:

* memulihkan heap property,
* setelah root berubah,
* atau setelah ekstraksi.

---

## 6.2 Mekanisme Kerja

Langkah:

1. Bandingkan parent dengan child.
2. Cari child terbesar.
3. Swap jika child lebih besar.
4. Ulangi ke bawah.

---

## 6.3 Kompleksitas Sift-Down

Tinggi heap:

h=\log n

Pada setiap level:
maksimal 2 perbandingan.

Maka:

Worst-case:

O(\log n)

---

## 6.4 Efisiensi Heapify Bottom-Up

Heap dibangun dari:

```python id="9lkb26"
for i in range(n//2 - 1, -1, -1)
```

Pendekatan ini:
lebih efisien dibanding insert satu per satu.

Kompleksitas total build heap:

O(n)

---

# 7. ANALISIS IN-PLACE HEAPSORT

## 7.1 Konsep In-Place HeapSort

Heapsort bekerja dengan:

1. membangun max heap,
2. menukar root dengan elemen terakhir,
3. mengurangi ukuran heap,
4. melakukan sift-down.

---

## 7.2 Mengapa Disebut In-Place

Karena:
sorting dilakukan langsung pada array asli.

Tidak ada:

* array tambahan,
* sublist,
* bucket,
* linked structure baru.

Tambahan memori:

O(1)

---

## 7.3 Mengapa Tetap O(n log n)

Setiap ekstraksi:
memerlukan sift-down:

O(\log n)

Dilakukan sebanyak:

n

Total:

O(n\log n)

---

## 7.4 Cache Locality

Heap berbasis array:
lebih baik dibanding pointer tree.

Karena:

* data tersimpan berdekatan,
* CPU cache lebih efisien,
* traversal memory lebih cepat.

---

## 7.5 Kelemahan HeapSort

Meskipun efisien:
HeapSort memiliki kelemahan:

1. Tidak stable.
2. Banyak swap.
3. Cache locality kalah dibanding Quick Sort.

---

# 8. COMPLETE BINARY TREE VALIDATION

## 8.1 Konsep Complete Binary Tree

Complete Binary Tree:

* seluruh level penuh,
* kecuali level terakhir,
* node terakhir terisi dari kiri ke kanan.

---

## 8.2 Validasi Menggunakan Indeks

Pada array size n:

Untuk setiap i:

* left = 2*i+1
* right = 2*i+2

Jika:
right ada tetapi left tidak ada,
maka tree tidak complete.

---

## 8.3 Pentingnya Validasi

Validasi penting karena:

* heap property bergantung pada struktur complete,
* mapping array menjadi invalid jika ada lubang,
* operasi heap dapat gagal.

---

# 9. DECISION TREE DAN NULL LINK

## 9.1 Konsep Decision Tree

Decision Tree digunakan untuk:

* decoding,
* parser,
* AI branching,
* Morse code,
* routing system.

---

## 9.2 Fungsi Null Link

Null link digunakan untuk:

* mendeteksi jalur tidak valid,
* menghentikan traversal,
* mencegah akses node kosong.

Contoh:
jika traversal mencapai None,
maka token dianggap invalid.

---

## 9.3 Mengapa Rekursi Lebih Cocok

Struktur tree bersifat:
hierarkis dan self-similar.

Rekursi:

* lebih natural,
* kode lebih sederhana,
* traversal lebih mudah dipahami.

Pendekatan iteratif:
biasanya membutuhkan:

* stack manual,
* state management tambahan.

---

# 10. ANALISIS KOMPLEKSITAS

| Struktur / Algoritma     | Time Complexity | Space Complexity |
| ------------------------ | --------------- | ---------------- |
| Build Expression Tree    | O(n)            | O(h)             |
| Evaluate Tree            | O(n)            | O(h)             |
| Build Max Heap           | O(n)            | O(1)             |
| Sift-Down                | O(log n)        | O(1)             |
| HeapSort                 | O(n log n)      | O(1)             |
| Complete Tree Validation | O(n)            | O(1)             |

Keterangan:

* n = jumlah node/elemen
* h = tinggi tree

---

# 11. KESIMPULAN

Pada proyek ini dilakukan implementasi
struktur data binary tree dan heap
dengan fokus utama:

* efisiensi memori,
* rekursi,
* manipulasi array,
* dan optimasi sorting.

Kesimpulan utama:

1. Expression Tree sangat efektif untuk
   merepresentasikan ekspresi matematika.

2. Rekursi merupakan pendekatan paling natural
   untuk traversal dan evaluasi tree.

3. Heap dapat dipetakan secara efisien ke array
   karena memenuhi properti complete binary tree.

4. Sift-down menjadi inti utama dalam
   pemulihan heap property.

5. In-place HeapSort sangat hemat memori
   karena tidak membutuhkan array tambahan.

6. HeapSort tetap mempertahankan
   kompleksitas O(n log n)
   meskipun dilakukan langsung pada array asli.

7. Validasi complete binary tree sangat penting
   agar mapping indeks heap tetap valid.

8. Pemahaman tree dan heap sangat penting
   dalam pengembangan:

   * compiler,
   * database,
   * operating system,
   * AI,
   * dan algoritma modern.

---

# =========================================================

# END OF FILE

# =========================================================

```
```
