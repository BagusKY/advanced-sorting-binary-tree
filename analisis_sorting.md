````md
# =========================================================
# ANALISIS ALGORITMA SORTING LANJUTAN
# =========================================================

## Mata Kuliah
Struktur Data

## Topik
Advanced Sorting Algorithms, Linked List Sorting,
Quick Sort Optimization, dan Analisis Kompleksitas.

## Bahasa Pemrograman
Python 3

---

# DAFTAR ISI

1. Pendahuluan
2. Analisis Radix Sort dan Keterbatasan Memori
3. Analisis Improved Merge Sort
4. Analisis Linked List Merge Sort
5. Analisis Quick Sort Worst-Case
6. Strategi Pivot Robust
7. Lower Bound Comparison Sort
8. Analisis Kompleksitas
9. Kesimpulan

---

# 1. PENDAHULUAN

Sorting merupakan salah satu proses paling fundamental
dalam ilmu komputer dan struktur data. Hampir seluruh
sistem modern menggunakan proses pengurutan data untuk:
- pencarian,
- indexing,
- optimasi query,
- machine learning,
- database,
- compiler,
- dan sistem operasi.

Pada proyek ini dilakukan implementasi beberapa algoritma
sorting tingkat lanjut dengan fokus utama pada:

- efisiensi memori,
- stabilitas pengurutan,
- manipulasi pointer,
- worst-case handling,
- serta optimasi rekursi.

Implementasi dilakukan tanpa menggunakan:
- list.sort()
- sorted()
- slicing array
- library sorting eksternal

Pendekatan ini bertujuan untuk memahami mekanisme internal
algoritma secara mendalam.

---

# 2. ANALISIS RADIX SORT DAN KETERBATASAN MEMORI

## 2.1 Konsep Dasar Radix Sort

Radix Sort merupakan algoritma non-comparison sorting
yang bekerja dengan memproses digit demi digit.

Algoritma ini mengelompokkan elemen berdasarkan:
- satuan,
- puluhan,
- ratusan,
- dan seterusnya.

Kompleksitas teoritis Radix Sort:

O(dn)

dengan:
- n = jumlah data
- d = jumlah digit maksimum

Radix Sort dapat mencapai performa linear
karena tidak melakukan perbandingan langsung antar elemen.

---

## 2.2 Permasalahan Memori pada Modul A

Pada implementasi standar, Radix Sort biasanya menggunakan:

- array bucket,
- queue,
- atau linked bucket.

Contoh umum:

```python
buckets = [queue() for _ in range(10)]
````

Masalah utama dari pendekatan tersebut adalah:

1. Membutuhkan alokasi struktur tambahan.
2. Setiap bucket menyimpan elemen sementara.
3. Konsumsi memori meningkat seiring jumlah data.

Pada skenario:

* 10^6 integer,
* embedded system,
* batas memori ketat,

pendekatan bucket tradisional menjadi tidak sesuai.

Karena:

* total memori tambahan tidak lagi O(1),
* melainkan mendekati O(n).

---

## 2.3 Mengapa Tidak Memenuhi O(1)

Batasan O(1) berarti:
jumlah memori tambahan harus konstan.

Namun bucket pada Radix Sort:

* bertambah mengikuti jumlah elemen,
* menyimpan redistribusi data,
* membutuhkan ruang proporsional terhadap n.

Sehingga:

Space Complexity:

O(n + k)

dengan:

* n = jumlah elemen
* k = jumlah bucket

Hal ini melanggar batasan soal.

---

## 2.4 Alternatif yang Lebih Realistis

Alternatif paling realistis adalah:

### In-Place Radix Sort

Namun implementasi ini:

* jauh lebih kompleks,
* sulit menjaga stabilitas,
* dan sering meningkatkan kompleksitas waktu.

Alternatif lain:

* menggunakan Quick Sort robust,
* atau Improved Merge Sort.

Karena kedua algoritma:

* lebih stabil,
* lebih mudah dikontrol,
* dan lebih aman pada sistem embedded.

---

# 3. ANALISIS IMPROVED MERGE SORT

## 3.1 Konsep Virtual Sublists

Implementasi Merge Sort klasik sering menggunakan slicing:

```python
left = arr[:mid]
right = arr[mid:]
```

Masalah:
setiap slicing membuat array baru.

Akibatnya:

* alokasi memori meningkat,
* overhead rekursi membesar,
* cache locality memburuk.

---

## 3.2 Pendekatan Virtual Sublists

Pada proyek ini digunakan:

* indeks first,
* mid,
* last.

Contoh:

```python
_merge_virtual(arr, 0, 4, 9)
```

Artinya:

* sublist kiri = index 0..4
* sublist kanan = index 5..9

Tanpa membuat array fisik baru.

Pendekatan ini disebut:

Virtual Sublists.

---

## 3.3 Penggunaan Single tmpArray

Hanya satu tmpArray dialokasikan di awal:

```python
tmp_array = [0] * len(arr)
```

Kemudian digunakan ulang pada seluruh rekursi.

Keuntungan:

* mengurangi fragmentasi memori,
* mengurangi alokasi dinamis,
* lebih efisien pada embedded system.

---

## 3.4 Stabilitas Merge Sort

Merge Sort bersifat stable apabila:

```python
if left <= right:
```

digunakan saat merge.

Jika nilai sama:

* elemen kiri dipilih lebih dahulu,
* urutan relatif asli tetap terjaga.

Hal ini sangat penting pada:

* database sorting,
* multi-key sorting,
* linked structure sorting.

---

# 4. ANALISIS LINKED LIST MERGE SORT

## 4.1 Mengapa Merge Sort Cocok untuk Linked List

Linked List tidak memiliki random access.

Akses:

* middle,
* last,
* index tertentu,

memerlukan traversal O(n).

Akibatnya:
Quick Sort menjadi kurang efisien.

Sebaliknya Merge Sort:

* hanya membutuhkan pointer manipulation,
* tidak membutuhkan akses acak,
* sangat cocok untuk linked list.

---

## 4.2 Teknik Fast-Slow Pointer

Digunakan untuk menemukan titik tengah
tanpa menghitung panjang linked list.

Pointer:

* slow bergerak 1 langkah
* fast bergerak 2 langkah

Saat fast mencapai akhir:
slow berada di tengah.

Kompleksitas:
O(n)

tanpa traversal tambahan.

---

## 4.3 Dummy Node dan Tail Reference

Pada proses merge digunakan:

```python
dummy = ListNode(0)
tail = dummy
```

Tujuan:

* menyederhanakan manipulasi pointer,
* menghindari special-case head,
* mempermudah append node.

Keuntungan:

* tidak membuat node baru,
* hanya memindahkan pointer .next,
* sangat hemat memori.

---

## 4.4 Kompleksitas Ruang

Karena tidak membuat node tambahan:

Space Complexity:
O(log n)

yang berasal dari:

* stack rekursi Merge Sort.

---

# 5. ANALISIS QUICK SORT WORST-CASE

## 5.1 Konsep Dasar Quick Sort

Quick Sort bekerja dengan:

* memilih pivot,
* melakukan partition,
* membagi array menjadi dua bagian.

Kompleksitas rata-rata:

O(n log n)

Namun worst-case:

O(n²)

---

## 5.2 Worst-Case Descending Array

Misal data:

```text
9 8 7 6 5 4
```

Jika pivot selalu elemen pertama:

Partition menjadi:

* kiri kosong,
* kanan berisi hampir seluruh data.

Akibatnya rekursi:

n
n-1
n-2
...

Kedalaman rekursi:
O(n)

Total operasi:
O(n²)

---

## 5.3 Perilaku Pointer left dan right

Pada partition:

* left bergerak mencari elemen > pivot
* right bergerak mencari elemen < pivot

Jika pivot buruk:
pointer menjadi tidak seimbang.

Hal ini menghasilkan:

* pembagian array tidak merata,
* rekursi sangat dalam,
* performa menurun drastis.

---

# 6. STRATEGI PIVOT ROBUST

## 6.1 Median-of-Three Pivot

Strategi:
ambil median dari:

* first,
* middle,
* last.

Tujuan:
mengurangi kemungkinan pivot ekstrem.

---

## 6.2 Keuntungan Median-of-Three

1. Mengurangi risiko worst-case.
2. Partition lebih seimbang.
3. Rekursi lebih dangkal.
4. Performa rata-rata meningkat.

---

## 6.3 Kelemahan pada Linked List

Pada singly linked list:

* akses middle membutuhkan traversal O(n),
* tidak ada random access.

Akibatnya:
median-of-three menjadi mahal.

Karena itu:
Quick Sort kurang cocok untuk linked list.

---

# 7. LOWER BOUND COMPARISON SORT

## 7.1 Lower Bound Ω(n log n)

Semua comparison sort memiliki lower bound:

Ω(n log n)

karena:
algoritma harus membedakan seluruh kemungkinan permutasi.

Dasarnya berasal dari:
Decision Tree Theory.

---

## 7.2 Mengapa Radix Sort Tidak Melanggar

Radix Sort:

* bukan comparison sort,
* tidak membandingkan elemen satu per satu.

Radix Sort memanfaatkan:

* digit,
* karakter,
* representasi numerik.

Karena itu:
tidak terikat pada lower bound comparison sort.

---

## 7.3 Asumsi Tersembunyi Radix Sort

Radix Sort efektif jika:

1. Jumlah digit kecil (d kecil)
2. Range digit terbatas (k kecil)

Jika:

* string sangat panjang,
* digit tidak terbatas,
* alphabet sangat besar,

maka performa linear tidak lagi praktis.

---

# 8. ANALISIS KOMPLEKSITAS

| Algoritma  | Best       | Average    | Worst      | Space    | Stable |
| ---------- | ---------- | ---------- | ---------- | -------- | ------ |
| Merge Sort | O(n log n) | O(n log n) | O(n log n) | O(n)     | Ya     |
| Quick Sort | O(n log n) | O(n log n) | O(n²)      | O(log n) | Tidak  |
| Radix Sort | O(dn)      | O(dn)      | O(dn)      | O(n+k)   | Ya     |

---

# 9. KESIMPULAN

Pada proyek ini dilakukan implementasi dan analisis
algoritma sorting tingkat lanjut dengan fokus utama pada:

* efisiensi memori,
* stabilitas sorting,
* pointer manipulation,
* dan optimasi worst-case.

Beberapa kesimpulan utama:

1. Improved Merge Sort sangat cocok untuk sistem
   dengan batasan memori karena menggunakan
   virtual sublists dan single tmpArray.

2. Merge Sort merupakan pilihan terbaik untuk
   singly linked list karena hanya membutuhkan
   manipulasi pointer.

3. Quick Sort memiliki performa tinggi,
   namun rentan terhadap worst-case apabila
   strategi pivot buruk.

4. Median-of-three pivot mampu mengurangi
   kemungkinan partition tidak seimbang.

5. Radix Sort dapat mencapai kompleksitas linear
   karena bukan comparison-based sorting.

6. Pemahaman kompleksitas waktu dan ruang sangat
   penting dalam pemilihan algoritma pada sistem nyata,
   terutama embedded system dengan resource terbatas.

---

# =========================================================

# END OF FILE

# =========================================================

```
```
