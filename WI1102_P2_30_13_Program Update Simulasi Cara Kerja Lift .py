# Program Lift Update

# KAMUS
# i,j,k,m,n                              : int
# Naik_Turun                             : str
# lantai_lift_sekarang, lantai_penumpang : int
# res, ans, banyak_lift                  : int
# list_lift                              : array [ ] of  int
# penumpang, total_beban                 : int
# dict_beban                             : dictionary {} of int
# lantai_tujuan                          : array [0 for i in range(penumpang)] of int
# banyak_masuk, orang_keluar             : int 
# keluar, masuk                          : str
# arah, keterangan                       : str
# cek                                    : boolean
# input_ulang                            : str


print("PROGRAM LIFT".center(60,"="))
import time

# ALGORITMA

# Prosedur dan Fungsi

# Prosedur membuka pintu lift
def buka_pintu():
    print("|"+"="*60+"|")
    print("|"+"PINTU LIFT TERBUKA".center(60,"-")+"|")
    print("|"+"SELAMAT DATANG DI LIFT".center(60,"-")+"|")
    print("|"+"="*60+"|")

# Prosedur menutup pintu lift
def tutup_pintu():
    print("\n|"+"="*60+"|")
    print("|"+"PINTU LIFT TERTUTUP".center(60,"-")+"|")

# Fungsi untuk menampilkan status lift
def status_lift(lantai_penumpang, arah, total_beban):
    # Mendefinisikan status naik, turun, atau stop
    if arah == "N": 
        keterangan = "NAIK"
    elif arah == "T":
        keterangan = "TURUN"
    else:
        keterangan = "STOP"
    print("\n|"+"="*60+"|")
    print("|"+"STATUS LIFT".center(60,"-")+"|")
    print("|"+f"LANTAI SAAT INI: {lantai_penumpang}".center(60,"-")+"|")
    print("|"+f"ARAH : {keterangan}".center(60,"-")+"|")
    print("|"+f"TOTAL BEBAN: {total_beban} KG".center(60,"-")+"|")
    print("|"+"-"*60+"|")
    print("|"+"SELAMAT JALAN".center(60,"-")+"|")
    print("|"+"HATI-HATI DI JALAN".center(60,"-")+"|")
    print("|"+"="*60+"|\n")

# Fungsi untuk menginput beban dalam lift
def input_beban(penumpang):
    # Inisialisasi variabel
    global total_beban 
    global dict_beban
    global m 
    print("="*60)
    while m <= penumpang:
        # Input beban untuk penumpang
        beban = int(input(f"Masukkan Total Beban (kg) Orang ke-{m}: "))

        # Cek apakah beban melebihi kapasitas lift
        if total_beban + beban > 800:
            print("\n|" + "=" * 60 + "|")
            print("|" + "LIFT KELEBIHAN KAPASITAS".center(60, "-") + "|")  # Peringatan kapasitas lift terlampaui
            print("|" + "SILAHKAN KURANGI BEBAN DALAM LIFT".center(60, "-") + "|")  # Instruksi untuk mengurangi beban
            print("|" + "=" * 60 + "|")

            # Tanyakan apakah ingin input ulang
            input_ulang = input("Apakah Ingin Input Ulang? (Y/N): ")
            if input_ulang.upper() == "Y":
                continue  # Jika ya, ulangi input
            else:
                m += 1  # Jika tidak, lanjutkan ke penumpang berikutnya

        else:
            # Jika beban tidak melebihi kapasitas, tambahkan ke total beban
            total_beban += beban
            dict_beban[f"Penumpang ke-{m}"] = beban  # Simpan data ke dictionary
            m += 1  # menambahkan m untuk mengindikasikan penumpang berikutnya

            # Tampilkan total beban
            print(f"Total Beban dalam Lift: {total_beban} kg ")
    print("="*60)
    return dict_beban, total_beban

# Fungsi untuk pergerakan lift
def pergerakan_lift(lantai_penumpang,penumpang):
    # Inisialisasi variabel
    global naik
    global turun
    global lantai_tujuan
    global k
    
    for i in range (penumpang): # looping sebanyak penumpang yang masuk
        cek = False 
        while cek == False: # looping untuk mengecek apakah input lantai tujuan penumpang melebihi lantai maksimal atau tidak
            lantai_tujuan_input = int(input(f"Masukkan lantai tujuan penumpang ke-{ k }: ")) # input lantai tujuan penumpang
            if lantai_tujuan_input > banyak_lantai:
                print("TUJUAN ANDA MELEBIHI LANTAI MAKSIMAL".center(60,"-")) # output ketika input lantai tujuan melebihi lantai maksimal
            else:
                cek = True
        lantai_tujuan.append(lantai_tujuan_input) # jika memenuhi syarat ( lantai tujuan tidak melebihi lantai maksimal ) akan dimasukkan ke list lantai_tujuan
        k += 1
    
    lantai_tujuan = sorted(set(lantai_tujuan)) # mengurutkan lantai tujuan dari yang terkecil serta menghapus lantai tujuan yang rangkap ( lebih dari satu )
    naik = [lantai for lantai in lantai_tujuan if lantai > lantai_penumpang] # lantai tujuan dibagi menjadi naik dan turun, tergantung posisi lift saat itu (lantai_penumpang)
    turun = [lantai for lantai in lantai_tujuan if lantai < lantai_penumpang]
    turun.reverse() # list turun di inverse dari paling besar ke paling kecil
    print("="*60)
    return naik, turun

# PEMANGGILAN LIFT
banyak_lantai = int(input("\nMasukkan Banyak Lantai: ")) # memasukkan banyak lantai pada gedung, ini juga menandakan lantai maksimal gedung tersebut
banyak_lift = int(input("\nMasukkan Banyak Lift: "))  # Masukkan banyak lift yang terdapat pada bangunan tersebut terlebih dahulu
lantai_penumpang = int(input("\nMasukkan lantai dimana posisi penumpang berada: ")) # Masukkan lantai penumpang ( artinya lantai dimana penumpang memanggil/memencet tombol lift)
list_lift = [0 for i in range (banyak_lift)] # List untuk menyimpan lantai lift berapa saja yang tersedia
lantai_lift_sekarang = 0 # definisikan terlebih dahulu untuk lantai_lift_sekarang ( artinya lantai dimana lift berada sekarang yang nantinya dipanggil ke lantai penumpang berada)
res = banyak_lantai  # definisikan variabel res ( variabel ini nantinya akan menjadi variabel penentu lift ke berapa yang akan digunakan)
ans = banyak_lantai # variabel untuk menentapkan jumlah lantai pada lift, yaitu dari variabel banyak_lantai
for i in range (0, banyak_lift): # looping sebanyak jumlah total lift yang diinput, looping ini berguna untuk mencari lantai terdekat dari lantai dimana penumpang menekan tombol lift dengan lift yang tersedia (pada list_lift)
    list_lift[i] = int(input(f"Posisi lift ke-{i+1} : ")) # memasukkan posisi lift ke dalam list_lantai
    if (abs(list_lift[i] - lantai_penumpang) < ans):  # if disini untuk menentukan apakah selisih dari lantai dimana penumpang menekan tombol lift dengan lantai dimana lift berada kurang dari variabel ans
        res = i+1 # variabel res untuk menentukan lift ke berapa yang digunakan
        ans = abs(list_lift[i] - lantai_penumpang) # ans berubah nilai nya dari nilai dari variabel banyak_lantai menjadi selisih dari lantai dimana penumpang menekan tombol lift dengan lantai dimana lift berada 
        lantai_lift_sekarang = list_lift[i]  # lantai_lift_sekarang didefinisikan menjadi salah satu lantai pada list list_lift yang selisihnya terkecil

print("\n|"+"="*60+"|")       
print("|"+f"LIFT YANG DIGUNAKAN ADALAH LIFT KE-{res}".center(60,"-")+"|") 
print("|"+"="*60+"|")

Naik_Turun = input("\nNaik(N) / Turun (T): ")  # masukkan opsi naik untuk turun, hal ini penting karena akan menentukan kemana lift harus bergerak terlebih dahulu
arah = Naik_Turun.upper()
print("\n|"+"="*60+"|") 
if lantai_penumpang > lantai_lift_sekarang: # kondisi jika lantai dimana penumpaCLSng berada lebih tinggi dibanding lift berada sekarang
    N = abs(lantai_lift_sekarang - lantai_penumpang) # N adalah jarak(mutlak) antara lantai lift yang tersedia dengan lantai penumpang berada
    for i in range (N): # sehingga proses lift bergerak, jumlahnya sesuai dengan jarak antara kedua tempat tersebut
        print("|"+f"LIFT MENUJU LANTAI {lantai_lift_sekarang + 1}".center(60,"-")+"|")
        time.sleep(1)
        lantai_lift_sekarang += 1 # jika lantai dimana penumpang berada lebih tinggi dibandingkan posisi lift maka lift akan terus bertambah posisinya, oleh karena itu ditambah dengan 1
        if lantai_lift_sekarang ==  lantai_penumpang: # posisi lift terus ditambah satu hingga sama dengan lantai dimana penumpang berada
            break # jika sudah sama maka lanjut ke tahap berikutnya
   
if lantai_lift_sekarang > lantai_penumpang: # kondisi jika lantai dimana posisi(lantai) lift sekarang lebih tinggi dari lantai dimana penumpang berada
    N = abs(lantai_lift_sekarang - lantai_penumpang) # konsepnya sama dengan yang di atas 
    for i in range (N):
        print("|"+f"LIFT MENUJU LANTAI {lantai_lift_sekarang - 1}".center(60,"-")+"|")
        time.sleep(1)
        lantai_lift_sekarang -= 1 # bedanya adalah pada kondisi ini, posisi penumpang lebih rendah dibandingkan dengan posisi lift sehingga posisi lift terus dikurangkan dengan satu
        if lantai_lift_sekarang ==  lantai_penumpang: # posisi lift terus dikurangi satu hingga sama dengan lantai dimana penumpang berada
            break
print("|"+f" LIFT TIBA DI LANTAI {lantai_penumpang}".center(60,"-")+"|") # lift telah tiba di lantai dimana penumpang berada
time.sleep(2)
buka_pintu()



# INPUT BEBAN
penumpang = int(input("\nMasukkan jumlah penumpang: ")) # input jumlah orang yang masuk
# Inisialisasi Variabel dan Dictionary
total_beban = 0
dict_beban = {} 
m = 1
input_beban(penumpang) # memanggil fungsi untuk input beban

# INPUT TUJUAN
# Inisialisasi Variabel dan List
naik =[]
turun= []
lantai_tujuan=[]
k = 1
pergerakan_lift(lantai_penumpang,penumpang) # memanggil fungsi untuk pergerakan lift

status_lift(lantai_penumpang, arah, total_beban) # muncul status lift

time.sleep(1)
tutup_pintu() # menutup pintu


# PERGERAKAN LIFT
while total_beban != 0: # Selama masih ada beban dalam lift, maka akan terus looping atau lift akan tetap beroperasi
    # Pergerakan naik 
    # Inisialisasi variabel untuk menentukan indeks pada list lantai_tujuan
    n = 0
    j = lantai_penumpang + 1 # j ditambah artinya lift bergerak naik
    while arah == "N": # ketika arah N (Naik) ( berdasarkan input N/T atau pergerakan lift ), maka lift akan terus bergerak ke atas hingga lantai tujuan teratas baru kemudian turun
        while n < len(naik): 
            while j <= naik[n]: # proses pergerakan lift dari lantai ke lantai
                print("|"+"="*60+"|")
                print("|"+f"LIFT MENUJU LANTAI {j}".center(60,"-")+"|")
                time.sleep(1)
                j += 1
            print("|"+f"LIFT TIBA DI LANTAI {naik[n]}".center(60,"-")+"|") # lift sampai di tujuan
            lantai_penumpang = naik[n] # nilai variabel lantai_penumpang sesuai dengan lift berada
            lantai_tujuan.remove(naik[n]) # menghapus lantai tujuan yang sudah dilewati
            time.sleep(2)
            buka_pintu()
           
           # Keluar masuk
            keluar = input("\nApakah ada penumpang yang keluar?(Y/N) : ") # input apakah ada orang yang keluar atau tidak
            if keluar.upper() == "Y":
                banyak_keluar = int(input("Berapa banyak yang keluar?: ")) # berapa banyak yang keluar
                if penumpang != 0:
                    for i in range(0,banyak_keluar): # looping sebanyak jumlah orang yang keluar
                        orang_keluar = int(input("Orang ke berapa yang keluar?: ")) # orang ke berapa yang keluar, untuk membantu mengidentifikasi beban yang akan dihapus
                        total_beban -= dict_beban[f"Penumpang ke-{orang_keluar}"] # menghapus atau mengurangi beban orang tersebut
            
            masuk = input("\nApakah ada penumpang yang masuk?(Y/N) : ") # input apakah ada orang yang masuk atau tidak
            if masuk.upper() == "Y":
                    banyak_masuk = int(input("Berapa banyak yang masuk?: ")) # berapa banyak yang masuk
                    penumpang += banyak_masuk
                    input_beban(penumpang) # memanggil fungsi untuk input beban berdasarkan jumlah orang yang masuk
                
                    pergerakan_lift(lantai_penumpang,banyak_masuk) # memanggil fungsi untuk menentukan lantai tujuan
                    n = -1 # nilai variabel diubah menjadi -1 karena list naik berubah dan artinya index harus dari 0 kembali
            
            if len(naik) == 0: # jika panjang list naik sudah 0 artinya semua lantai tujuan sudah tercapai maka arah akan berubah menjadi turun ( bergerak menuju lantai dibawah )
                arah = "T"
            if total_beban == 0 : # Namun, jika sudah tidak ada lagi beban dalam lift, maka arah akan berubah menjadi STOP artinya sudah berhenti (lift berhenti beroperasi)
                arah = "STOP"
            
            status_lift(lantai_penumpang, arah, total_beban) # muncul status lift
            tutup_pintu() # menutup pintu lift
            n += 1
            
    # Pergerakan turun ( Logika berpikirnya sama dengan pergerakan naik )
    n = 0
    j = lantai_penumpang - 1 # hanya saja variabel j dikurang terlebih dahulu, menandakan lift bergerak turun 
    while arah == "T":  
        while n < len(turun):
            while j >= turun[n]:
                print("|"+"="*60+"|")
                print("|" + f"LIFT MENUJU LANTAI {j}".center(60, "-") + "|")
                time.sleep(1)
                j -= 1
            print("|" + f" LIFT TIBA DI LANTAI {turun[n]}".center(60, "-") + "|")
            lantai_penumpang = turun[n]
            lantai_tujuan.remove(turun[n])
            time.sleep(2)
            buka_pintu()
            

            keluar = input("\nApakah ada penumpang yang keluar?(Y/N) : ") 
            if keluar.upper() == "Y":
                banyak_keluar = int(input("Berapa banyak yang keluar?: "))
                if penumpang != 0:
                    for i in range(0,banyak_keluar):
                        orang_keluar = int(input("Orang ke berapa yang keluar?: "))
                        total_beban -= dict_beban[f"Penumpang ke-{orang_keluar}"]

            masuk = input("\nApakah ada penumpang yang masuk?(Y/N) : ")
            if masuk.upper() == "Y":
                    banyak_masuk = int(input("Berapa banyak yang masuk?: "))
                    penumpang += banyak_masuk
                    input_beban(penumpang)
                    arah = "T"
                    pergerakan_lift(lantai_penumpang,banyak_masuk)
                    n = -1
            
            if len(turun) == 0:
                arah = "N"
            if total_beban == 0:
                arah = "STOP"

            status_lift(lantai_penumpang, arah, total_beban)
            tutup_pintu()
            n += 1
        
         


 # Program lift selesai
print("|"+"="*60+"|")
print("|"+"AKHIR DARI PROGRAM LIFT".center(60,"-")+"|")
print("|"+"="*60+"|")
