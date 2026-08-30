# program 2.1
print("hello world");
# program 2.2
# variabel adalah tempat menyinpan data
# menaruh / assignment nilai
# di python tidak perlu deklerasi

a = 10
b = 5
jarak = 100
# pemanggilan
print("nilai a = ", a)
print("nilai b = ", b)
print("nilai jarak = ", jarak)

# penamaaan variabel

nilai_a = 20 # dengan menggunakan underscore
ribu10 = 10000 # nama variabel tidak boleh diawali dengan angka
nilaib = 10 #tidak boleh menggunakan spasi

# pemanggilan kedua
print("nilai a = ", a)
a = 7
print("nilai a = ", a) # mengambil nilai a yang baru

#assignment inderect
b = a
print("nilai b = ", b)

# program 2.3
# tipe data
data_integer = 10 # data yang berupa bilangan bulat
print("data = ", data_integer, ", type = ", type(data_integer)) 

data_float = 10.5 # data yang berupa bilangan desimal
print("data = ", data_float, ", type = ", type(data_float))

data_string = "hello" # data yang berupa teks
print("data = ", data_string, ", type = ", type(data_string))

data_boolean = True
print("data = ", data_boolean, ", type = ", type(data_boolean))

# program 2.4
# casting tipe data
# merubah dari satu tipe data ke tipe data lain

# integer ke tipe data lain
data_int = 10
data_float = float(data_int)
data_str = str(data_int)
data_bool = bool(data_int) # akan false jika 0, selain itu true

print("data = ", data_float, ", type = ", type(data_float))
print("data = ", data_str, ", type = ", type(data_str))
print("data = ", data_bool, ", type = ", type(data_bool))

# float ke tipe data lain
data_float = 9.5
data_int = int(data_float) # akan dibulatkan ke bawah
data_str = str(data_float)
data_bool = bool(data_float)

print("data = ", data_int, ", type = ", type(data_int))
print("data = ", data_str, ", type = ", type(data_str))
print("data = ", data_bool, ", type = ", type(data_bool))

# string ke tipe data lain
data_str = "50"
data_int = int(data_str)
data_float = float(data_str)
data_bool = bool(data_str)

print("data = ", data_int, ", type = ", type(data_int))
print("data = ", data_float, ", type = ", type(data_float))
print("data = ", data_bool, ", type = ", type(data_bool))

# program 2.5
# input data user
nama = input("masukkan nama: ") #data yang dimasukan selalu string
print("hello ", nama, ",type = ", type(nama))

# jika ingin tipe data lain
umur = int(input("masukkan umur: "))
print("umur anda ", umur, ",type = ", type(umur))

suhu = float(input("masukkan suhu: "))
print("suhu hari ini ", suhu, ",type = ", type(suhu))

cuaca = bool(int(input("masukkan cuaca (1 = hujan, 0 = tidak hujan): ")))
print("cuaca hari ini ", cuaca, ",type = ", type(cuaca))
