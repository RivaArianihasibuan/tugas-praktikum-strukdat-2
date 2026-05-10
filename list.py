#1.List
thislist = ["apple", "banana", "cherry"]
print(thislist)

#List duflikat
thislist = ["apple", "banana", "cherry", "apple", "cherry"]
print(thislist)

#Panjang Daftar
thislist = ["apple", "banana", "cherry"]
print(len(thislist))

#Daftar Item - Tipe Data string, int, dan boolean:
list1 = ["apple", "banana", "cherry"]
list2 = [1, 5, 7, 9, 3]
list3 = [True, False, False]

#berisi nilai string, bilangan bulat, dan boolean:
list1 = ["abc", 34, True, 40, "male"]

#Konstruktor list()
thislist = list(("apple", "banana", "cherry")) # note the double round-brackets
print(thislist)
print("_________________________________________________________")

#2.Access List Items
#Cetak item kedua dari daftar:
thislist = ["apple", "banana", "cherry"]
print(thislist[1])

#Pengindeksan Negatif Cetak item terakhir dari daftar:
thislist = ["apple", "banana", "cherry"]
print(thislist[-1])

#Rentang Indeks Kembalikan item ketiga, keempat, dan kelima:
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:5])

#mengembalikan item dari awal hingga, tetapi TIDAK termasuk, "kiwi":
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[:4])

#mengembalikan item dari "cherry" hingga akhir:
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[2:])

#Rentang Indeks Negatif mengembalikan item dari "jeruk" (-4) hingga, tetapi TIDAK termasuk "mangga" (-1):
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "melon", "mango"]
print(thislist[-4:-1])

#apakah "apel" ada dalam daftar: 
thislist = ["apple", "banana", "cherry"]
if "apple" in thislist:
  print("Yes, 'apple' is in the fruits list")
print("___________________________________________________")

#3.Change List Items
#Ubah Nilai Item
thislist = ["apple", "banana", "cherry"]
thislist[1] = "blackcurrant"
print(thislist)

#Mengubah Rentang Nilai Item 
#Ganti nilai "pisang" dan "ceri" dengan nilai "kismis hitam" dan "semangka":
thislist = ["apple", "banana", "cherry", "orange", "kiwi", "mango"]
thislist[1:3] = ["blackcurrant", "watermelon"]
print(thislist)

#Ubah nilai kedua dengan menggantinya dengan dua nilai baru:
thislist = ["apple", "banana", "cherry"]
thislist[1:2] = ["blackcurrant", "watermelon"]
print(thislist)

#Ubahlah nilai kedua dan ketiga dengan menggantinya dengan satu nilai:
thislist = ["apple", "banana", "cherry"]
thislist[1:3] = ["watermelon"]
print(thislist)
print("_____________________________________________________")

#4.Add List Items
#Tambahkan Item Menggunakan append()metode untuk menambahkan item:
thislist = ["apple", "banana", "cherry"]
thislist.append("orange")
print(thislist)

#Sisipkan sebuah item sebagai posisi kedua:
thislist = ["apple", "banana", "cherry"]
thislist.insert(1, "orange")
print(thislist)

#Perluas Daftar Tambahkan elemen-elemen dari tropicalke thislist:
thislist = ["apple", "banana", "cherry"]
tropical = ["mango", "pineapple", "papaya"]
thislist.extend(tropical)
print(thislist)

#Tambahkan Iterable Apa Pun 
#Menambahkan elemen-elemen dari sebuah tuple ke dalam sebuah daftar:
thislist = ["apple", "banana", "cherry"]
thistuple = ("kiwi", "orange")
thislist.extend(thistuple)
print(thislist)
print("_________________________________________________________")

#5.Remove List Items 
#Metode ini remove()menghapus item yang ditentukan.Hapus "pisang":
thislist = ["apple", "banana", "cherry"]
thislist.remove("banana")
print(thislist)

#Metode ini pop()menghapus indeks yang ditentukan.Hapus item kedua:
thislist = ["apple", "banana", "cherry"]
thislist.pop(1)
print(thislist)

#Hapus item terakhir:
thislist = ["apple", "banana", "cherry"]
thislist.pop()
print(thislist)

#Kata kunci tersebut deljuga menghapus indeks yang ditentukan:
#Hapus item pertama:
thislist = ["apple", "banana", "cherry"]
del thislist[0]
print(thislist)

#Hapus seluruh daftar:
thislist = ["apple", "banana", "cherry"]
del thislist

#Metode ini clear()bersihkan daftar.
thislist = ["apple", "banana", "cherry"]
thislist.clear()
print(thislist)
print("___________________________________________________________")

#6.Loop Lists
#Cetak semua item dalam daftar, satu per satu menggunakan for perulangan:
thislist = ["apple", "banana", "cherry"]
for x in thislist:
   print(x)

#Gunakan fungsi ` range()and` len()untuk membuat objek iterable yang sesuai.
thislist = ["apple", "banana", "cherry"]
for i in range(len(thislist)):
  print(thislist[i])

#menggunakan whileperulangan untuk menelusuri semua nomor indeks.
thislist = ["apple", "banana", "cherry"]
i = 0
while i < len(thislist):
  print(thislist[i])
  i = i + 1
print("__________________________________________________________")  

#7.List Comprehension
#harus menulis forpernyataan dengan uji kondisional di dalamnya:
fruits = ["apple", "banana", "cherry", "kiwi", "mango"]
newlist = []

for x in fruits:
  if "a" in x:
    newlist.append(x)

print(newlist)


#fruits = ["apple", "banana", "cherry", "kiwi", "mango"]

newlist = [x for x in fruits if "a" in x]

print(newlist)

#Tanpa ifpernyataan apa pun:
newlist = [x for x in fruits]

# menggunakan range()fungsi tersebut untuk membuat objek yang dapat diiterasi:
newlist = [x for x in range(10)]

#Hanya terima angka yang lebih kecil dari 5:
newlist = [x for x in range(10) if x < 5]

#Ekspresi
#Ubah nilai-nilai dalam daftar baru menjadi huruf besar:
newlist = [x.upper() for x in fruits]

#Atur semua nilai dalam daftar baru menjadi 'hello':
newlist = ['hello' for x in fruits]

#Kembalikan "jeruk" sebagai ganti "pisang":
newlist = [x if x != "banana" else "orange" for x in fruits]
print("__________________________________________________________________________________")

#8.Sort Lists
#Urutkan daftar secara alfabetis:
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort()

#Urutkan daftar secara numerik:
thislist = [100, 50, 65, 82, 23]
thislist.sort()
print(thislist)

#gunakan argumen kata kunci reverse = True:
thislist = ["orange", "mango", "kiwi", "pineapple", "banana"]
thislist.sort(reverse = True)
print(thislist)

#Urutkan daftar secara menurun:
thislist = [100, 50, 65, 82, 23]
thislist.sort(reverse = True)
print(thislist)

#Urutkan daftar berdasarkan seberapa dekat angka tersebut dengan 50:
def myfunc(n):
  return abs(n - 50)

thislist = [100, 50, 65, 82, 23]
thislist.sort(key = myfunc)
print(thislist)

#urutan dari huruf besar dan kecil dapat memberikan hasil yang tidak terduga:
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort()
print(thislist)

#urutan daftar tanpa memperhatikan huruf besar/kecil:
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.sort(key = str.lower)
print(thislist)

#Balikkan urutan item dalam daftar:
thislist = ["banana", "Orange", "Kiwi", "cherry"]
thislist.reverse()
print(thislist)
print("___________________________________________________________________________")

#9.Copy Lists
#Buat salinan daftar dengan copy()metode berikut:
thislist = ["apple", "banana", "cherry"]
mylist = thislist.copy()
print(mylist)

#Buat salinan daftar dengan list()metode berikut:
thislist = ["apple", "banana", "cherry"]
mylist = list(thislist)
print(mylist)

#Buat salinan daftar dengan :operator:
thislist = ["apple", "banana", "cherry"]
mylist = thislist[:]
print(mylist)

#Join Lists
#Gabungkan dua daftar:
list1 = ["a", "b", "c"]
list2 = [1, 2, 3]

list3 = list1 + list2
print(list3)

#Tambahkan list2 ke list1:
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

for x in list2:
  list1.append(x)

print(list1)

#Gunakan extend()metode untuk menambahkan list2 di akhir list1:
list1 = ["a", "b" , "c"]
list2 = [1, 2, 3]

list1.extend(list2)
print(list1)


