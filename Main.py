import pandas as pd
import os
import time
from datetime import date, timedelta, datetime
import string


def AppMain():
    _rule = list(string.ascii_uppercase + string.ascii_uppercase + string.digits + string.punctuation)
    non_rule = list(string.whitespace)
    dataframe = pd.read_csv("DataBase/DataPengguna.csv")
    dataframe = pd.DataFrame(dataframe)
    data_dict = dataframe.to_dict(orient='records')
    status_after = ''
    status_ = ''
    Username = ''
    produk_file = 'DataBase/DataProduk.csv'
    def FormBerhenti():
        os.system('cls')
        print("Selamat Tinggal V_V")
        time.sleep(1)
    def FormLogin():
        try:
            data_Log = pd.read_csv("DataBase/DataLog.csv")
            dictLog = data_Log.to_dict(orient='records')[0] #Dijadikan dictionary tunggal
            nonlocal status_
            nonlocal status_after
            nonlocal Username
            if (dictLog['statusLog'] == False):
                print("Belum Login, Tunggu Sebentar...")
                time.sleep(1)
                os.system('cls')
                Username = str(input("Masukan Username: "))
                Password = str(input("Masukan Password: "))
                print('============ LOGIN ============')
                for x in data_dict:
                    if (Username == x['username'] and Password == x['password']):
                        print("Username Valid dan Password Valid")
                        status_after = x['status']     
                FormFitur(Username,Password,status_after)
            elif (dictLog['statusLog'] == True):
                print("Akun telah Login, Tunggu Sebentar...")
                time.sleep(2)
                Username = dictLog['user']
                Password = dictLog['password']
                status_after = dictLog['status']
                FormFitur(Username,Password,status_after)
        except Exception as e:
            data_logout = {
            "user": [""],
            "password": [""],
            "status": [""],
            "statusLog": [False]
            }
            dtLog = pd.DataFrame(data_logout)
            dtLog.to_csv("DataBase/DataLog.csv", index=False)
            print('LogOut Berhasil\n\nDengan Error: ', e)
            input('(Enter) untuk lanjut')
            FormMasuk()
        
    def FormDaftar():
        
        cek_kondisi = True
        os.system('cls')
        print(f"{_rule}, {non_rule}")
        print('====== Daftar ======')
        Username = str(input("Buat Username: "))
        try:
            if (len(Username) < 8) and (len(Username.lstrip()) < 8):
                raise Exception("Karakter Kurang dari 8")
            for x in data_dict:
                if (Username == x['username']):
                    raise Exception("Nama sudah ada")
        except Exception as e:
            print(e)
            input("\n(Enter) Untuk lanjut")
            FormDaftar()
        while cek_kondisi == True:
            try:
                os.system('cls')
                print('====== Daftar ======')
                Password = str(input("Buat Password: "))
                for x in Password:
                    if x in non_rule:
                        raise Exception("Tidak boleh menggunakan spasi")
                if (len(Password) < 8) and (len(Password.lstrip() < 8)):
                    print("Karakter password kurang dari 8")
                    input("(Enter) untuk ulangi")
                    continue
                else:
                    cek_kondisi = False
            except Exception as e:
                print(f'{e}')
                continue
        status_ = pilihStatus()
        buatStatus(Username, Password, status_) #Bikin Status
        #Lanjut disini    
    def FormDaftarKustomer():
        cek_kondisi = True
        os.system('cls')
        print('====== Daftar ======')
        Username = str(input("Buat Username: "))
        try:
            for x in Username:
                if x in non_rule:
                    raise Exception("Mengandung Spasi")
            if (len(Username) < 8) and (len(Username.lstrip()) < 8):
                raise Exception("Karakter Kurang dari 8")
            for x in data_dict:
                if (Username == x['username']):
                    raise Exception("Nama sudah ada")
        except Exception as e:
            print(e)
            input("\n(Enter) Untuk lanjut")
            FormDaftarKustomer()
        while cek_kondisi == True:
            try:
                os.system('cls')
                print('====== Daftar ======')
                Password = str(input("Buat Password: "))
                for x in Password:
                    if x in non_rule:
                        raise Exception("Tidak boleh menggunakan spasi")
                if (len(Password) < 8) and (len(Password.lstrip() < 8)):
                    print("Karakter password kurang dari 8")
                    input("(Enter) untuk ulangi")
                    continue
                else:
                    cek_kondisi = False
            except Exception as e:
                print(f'{e}')
                continue
        status_ = 'kustomer'
        print("Akun anda terdaftar sebagai Kustomer")
        time.sleep(1)
        buatStatus(Username, Password, status_)
    def FormFitur(Username,Password,status_after):
        data_login = {
            "user": [Username],
            "password": [Password],
            "status": [status_after],
            "statusLog": [True]
        }
        dtLog = pd.DataFrame(data_login)
        dtLog.to_csv("DataBase/DataLog.csv", index=False)
        print('Login Berhasil')   
        time.sleep(1) 
        if status_after == 'admin':
            FormFitur_Admin(Username,status_after)
        elif status_after == 'kustomer':
            FormFitur_Kustomer(Username,status_after)
        else:
            print('Invalid Status')
            FormLogin()

    def FormFitur_Admin(Username,status_after):
        os.system('cls')
        print('============ ADMIN ============')
        print('\nUser\t:', Username)
        print('Status\t:', status_after)
        input('\n(Enter) untuk lanjut')
        Fitur_Admin()

    def Fitur_Admin():
        os.system('cls')
        print('============ ADMIN ============')
        print('#Beranda Admin\n\n1. Kelola Produk\n2. Histori Transaksi\n3. Laporan Penjualan\n4. Kelola Akun\n0. Keluar\ne. Logout')
        pilih = str(input('\nPilih: '))
        match pilih:
            case '0':
                print('Keluar')
                time.sleep(0.7)
            case '1':
                Kelola_produk()
            case '2':
                Histori_transaksi()
            case '3':
                Laporan_transaksi()
            case '4':
                Kelola_akun()
            case 'e':
                Logout()
            case _:
                print('Input Tidak Valid')
    def tampilan_customer():
        os.system('cls')
        print('======== KUSTOMER ========')
    def FiturKustomer():
        while True:
            tampilan_customer()
            print('')
            print('1. Tampilkan produk')
            print('2. Beli Produk')
            print('3. Histori Transaksi')
            print('4. Search Produk')
            print('e. Logout')
            pilihan = input('\nPilih : ')
            if pilihan == '1':
                tampilan_stok()
                input("Enter untuk kembali")
            if pilihan == '2':
                beli_produk()
                input("Enter untuk kembali")
            elif pilihan == '3':
                histori_transaksi()
                input('Enter untuk kembali')
            elif pilihan == '4':
                search_produk()
                input('Enter untuk kembali')
            elif pilihan == "e":
                Logout()
    def FormFitur_Kustomer(Username,status_after):
        os.system('cls')
        print('============ KUSTOMER ============')
        print('\nUser\t: ', Username)
        print('Status\t: ', status_after)
        input('\n(Enter) untuk lanjut')
        FiturKustomer()
        
    def tampilan_stok():
        os.system('cls')
        try:
            df = pd.read_csv('DataBase/DataProduk.csv')
            print("\n=== DAFTAR STOK PRODUK ===")
            print(df.to_string(index=False))
        except:
            print('Gagal menampilkan data')
            time.sleep(1)
            FormFitur_Kustomer()
        return df

    def beli_produk():
        try:
            data_Log = pd.read_csv("DataBase/DataLog.csv")
            dictLog = data_Log.to_dict(orient='records')[0]
            user = dictLog['user']
        except:
            print('Gagal membaca data log')
        os.system('cls')
        tampilan_customer()
        df = pd.read_csv('DataBase/DataProduk.csv')
        df = tampilan_stok()
        try:
            while True:
                kode = int(input("\nMasukkan kode produk yang ingin dibeli (0 untuk keluar): "))
                
                if kode == 0:
                    print("Terima kasih telah berbelanja!")
                    break
                produk_filter = df[df['kode'].astype(int) == kode]
                produk = pd.DataFrame(produk_filter)
                
                nama_produk = produk['produk'].values[0]
                stok_tersedia = produk['stok'].values[0]
                harga = produk['harga(Kg)'].values[0]

                print(f"\nProduk: {nama_produk}")
                print(f"Stok tersedia: {stok_tersedia} kg")
                print(f"Harga per kg: Rp {harga:,}")

                jumlah = float(input("Masukkan jumlah yang ingin dibeli (kg): "))

                if jumlah <= 0:
                    print("Jumlah harus lebih dari 0!")
                    continue
                    
                if jumlah > stok_tersedia:
                    print(f"Stok tidak mencukupi! Stok tersedia: {stok_tersedia} kg")
                    continue
                
                total_harga = jumlah * harga

                print(f"\n=== RINCIAN PEMBELIAN ===")
                print(f"Produk: {nama_produk}")
                print(f"Jumlah: {jumlah} kg")
                print(f"Harga per kg: Rp {harga:,}")
                print(f"Total Harga: Rp {total_harga:,}")

                konfirmasi = input("\nApakah Anda yakin ingin membeli? (y/t): ").lower()
                if konfirmasi == 'y':
                    df.loc[df['kode'] == kode, 'stok'] = stok_tersedia - jumlah
                    df.to_csv('DataBase/DataProduk.csv', index=False)
                    simpan_histori_transaksi(kode, nama_produk, jumlah, harga, total_harga, user)

                    print(f"\nMantap Pembelian berhasil!")
                    print(f"Stok {nama_produk} tersisa: {stok_tersedia - jumlah} kg")
                    print(f"Total yang harus dibayar: Rp {total_harga:,}")

                    beli_lagi = input("\nApakah ingin membeli produk lain? (y/t): ").lower()
                    tampilan_stok()
                    if beli_lagi != 'y':
                        print("Terima kasih telah berbelanja!")
                        break
                else:
                    print("Pembelian dibatalkan.")
                    continue
        except Exception as e:
            os.system('cls')
            print(f"\n=== ERROR 404 :(\n")
            print("Input tidak valid! Masukkan angka yang benar.")
            time.sleep(2)
            beli_produk()


    def update_stok_csv(kode_produk, jumlah_dibeli):
        try:
            df = pd.read_csv('DataBase/DataProduk.csv')
            index_produk = df[df['kode'] == kode_produk].index[0]
            stok_sekarang = df.loc[index_produk, 'stok']
            nama_produk = df.loc[index_produk, 'produk']

            if stok_sekarang < jumlah_dibeli:
                print(f" Stok {nama_produk} tidak mencukupi!")
                print(f"   Stok tersedia: {stok_sekarang} kg")
                return False
            
            stok_baru = stok_sekarang - jumlah_dibeli
            df.loc[index_produk, 'stok'] = stok_baru
            df.to_csv('DataBase/DataProduk.csv', index=False)
            
        except Exception as e:
            print(f" Error saat update stok: {e}")
            return False


    def simpan_histori_transaksi(kode, nama_produk, jumlah, harga_per_kg, total_harga, user):
        tampilan_customer()
        histori = {
            'kode_produk': [kode],
            'nama_produk': [nama_produk],
            'jumlah_kg': [jumlah],
            'harga_per_kg': [harga_per_kg],
            'total_harga': [total_harga],
            'user' : [user],
            'tanggal' : [date.today()]
        }
        
        df_baru = pd.DataFrame(histori)

        try:
            df_histori = pd.read_csv('Database/DataTransaksi.csv')
            df_histori = pd.concat([df_histori, df_baru], ignore_index=True)
            df_histori.to_csv('Database/DataTransaksi.csv', index=False)
        except FileNotFoundError:
            df_histori = df_baru
        

    def histori_transaksi():
        data_Log = pd.read_csv("DataBase/DataLog.csv")
        dictLog = data_Log.to_dict(orient='records')[0]
        user = dictLog['user']
        os.system('cls')
        try:
            df_histori = pd.read_csv('Database/DataTransaksi.csv')
            if df_histori.empty:
                print("Belum ada data histori pembelian.")
                return
            # 3️⃣ Filter baris berdasarkan kolom "user"
            df_user_histori = df_histori[df_histori['user'] == user]
            df_histori = pd.DataFrame(df_user_histori)
            df_gabung = df_histori.groupby(['kode_produk', 'nama_produk']).agg({
                'jumlah_kg': 'sum',
                'harga_per_kg': 'first',
                'total_harga': 'sum'
            }).reset_index()
            
            print("\n=== HISTORI PEMBELIAN ===")
            print(df_gabung.to_string(index=False))

            total_pembelian = df_gabung['total_harga'].sum()
            total_kg = df_gabung['jumlah_kg'].sum()
            print(f"\n=== RINGKASAN ===")
            print(f"Total Seluruh Pembelian: Rp {total_pembelian:,.2f}")
            print(f"Total Berat: {total_kg:.2f} kg")
            print(f"Jumlah Jenis Barang: {len(df_gabung)} jenis")
            
        except FileNotFoundError:
            print("Belum ada data histori pembelian.")

    #FITUR2 LANJUTAN
    def Kelola_produk():
        while True:
            try:
                os.system('cls')
                print('============ ADMIN ============')
                print('\n1. Tambah rempah \n2. Hapus rempah \n3. Ubah rempah\ne. Kembali')
                pilih = str(input("\nPilih: "))
                match pilih:
                    case '1':
                        tambah_rempah()
                    case '2':
                        hapus_rempah()
                    case '3':
                        ubah_rempah()
                    case 'e':
                        Fitur_Admin()
                    case _:
                        print('Input tidak valid')
                        Fitur_Admin()
                input('(Enter) Untuk lanjut')
            except:
                os.system('cls')
                print('Terjadi Kesalahan')
                Fitur_Admin()
                break
        #
    def search_produk():
        os.system('cls')
        try:
            df = pd.read_csv('DataBase/DataProduk.csv')
        except FileNotFoundError:
            print('File stock tidak ditemukan')
        
        while True:
            print('\n===== SEARCH PRODUK =====')
            print('1. Cari Nama Produk')
            print('2. Cari Kode Produk')
            print('3. Cari bedasarkan Harga')
            print('4. Cari bedasarkan stok')
            print('5. Tampilan Semua Produk')
            print('6. Kembali Menu Utama')

            pilihan = input('\nMasukkan pilihan [1]/[2]/[3]/[4]/[5]/[6]: ')
            if pilihan == "":
                continue
            if pilihan == '1':
                cari_nama(df)
            elif pilihan == '2':
                cari_kode(df)
            elif pilihan == '3':
                filter_harga(df)
            elif pilihan == '4':
                filter_stok(df)
            elif pilihan == '5':
                tampilan_semua(df)
            elif pilihan == '6':
                break
            else:
                print('pilihan tidak valid!')

            if pilihan != '6':
                input('\nTekan enter untuk kembali')
                os.system('cls')
                tampilan_customer()
    def cari_nama(df):
        try:
            nama = input('Masukan nama produk: ').lower()
            hasil = df[df['produk'].str.lower().str.contains(nama)]
        except:
            print('Terjadi Kesalahan')
        hasil_search(hasil, f'Hasil pencarian "{nama}"')

    def cari_kode(df):
        try:
            kode = int(input('Masukkan kode produk: '))
            hasil = df[df['kode'] == kode]
            hasil_search(hasil, f'Kode produk: {kode}')
        except ValueError:
            print('Kode harus angka!')
            
    def filter_harga(df):
        while True:
            os.system('cls')
            tampilan_customer()
            print('\n======== Filter Harga =========')
            print('1. Produk Termahal')
            print('2. Produk Termurah')
            print('3. Rentang Harga')
            print('4. Kembali ke menu search')
            try:
                pilihan = int(input('Masukkan pilihan [1]/[2]/[3]/[4]: '))
            except ValueError:
                print('Pilihan harus angka!')
                input('\nTekan enter untuk kembali')
                continue
            if pilihan == 1:
                hasil = df.nlargest(5, 'harga(Kg)')
                hasil_search(hasil, 'produk termahal')
                input('\nTekan enter untuk kembali')
                continue
            elif pilihan == 2:
                hasil = df.nsmallest(5, 'harga(Kg)')
                hasil_search(hasil, 'produk termurah')
                input('\nTekan enter untuk kembali')
            elif pilihan == 3:
                try:
                    min_harga = int(input('Masukkan harga minimum: '))
                    max_harga = int(input('Masukkan harga maximum: '))
                    if min_harga > max_harga:
                        print('Harga minimum tidak boleh lebih besar dari harga maximum!')
                        input('\nTekan enter untuk kembali')
                        continue
                    hasil = df[(df['harga(Kg)'] >= min_harga) & (df['harga(Kg)'] <= max_harga)]
                    hasil_search(hasil, f'Harga Rp {min_harga:,} - Rp {max_harga:,}')
                    input('\nTekan enter untuk kembali ke menu filter harga!')
                except ValueError:
                    print('Harga harus angka!')
                    input('\nTekan enter untuk kembali')
            elif pilihan == 4:
                break
            else:
                print('pilihan tidak valid')
                input('\nTekan enter untuk kembali')
                FiturKustomer()

    def filter_stok(df):
        print('\n===== Filter Stok =====')
        print('1. Stok tersedia (> 0)')
        print('2. Stok sedikit (< 10)')
        print('3. Stok banyak (>= 20)')
        print('4. Stok habis (0)')

        try:
            pilihan = int(input('Masukkan pilihan [1]/[2]/[3]: '))
        except ValueError:
            print('Pilihan harus angka!')

        if pilihan == 1:
            hasil = df[df['stok'] > 0]
            hasil_search(hasil, 'Stok tersedia')
        elif pilihan == 2:
            hasil = df[df['stok'] < 10]
            hasil_search(hasil, 'Stok sedikit (< 10)')
        elif pilihan == 3:
            hasil = df[df['stok'] >= 20]
            hasil_search(hasil, 'Stok sedikit (>= 20)')
        elif pilihan == 4:
            hasil = df[df['stok'] == 0]
            hasil_search(hasil, 'Stok habis')
        else:
            print('pilihan tidak valid!')

    def hasil_search(hasil, judul):
        print('\n===== {} ====='.format(judul))

        if hasil.empty:
            print('Tidak ada produk yang ditemukan!')
            return
        
        print(f'Ditemukan {len(hasil)} produk:')
        print(hasil.to_string(index=False))

    def tampilan_semua(df):
        hasil_search(df, 'Semua produk')

    def Kelola_akun():
        nonlocal data_dict
        dataframe = pd.read_csv("DataBase/DataPengguna.csv")
        dataframe = pd.DataFrame(dataframe)
        data_dict = dataframe.to_dict(orient='records')
        os.system('cls')
        print('============ ADMIN ============')
        print('#Fitur Kelola Akun')
        print('\n1. Cek Akun Terdaftar\n2. Daftar Akun\n3. Hapus Akun\ne. Kembali')
        try:
            pilih = str(input("\nPilih: "))
        except:
            print('Input Tidak Valid')
            time.sleep(1)
            Fitur_Admin()
        match pilih:
            case '1':
                os.system('cls')
                print('============ ADMIN ============')
                print('#Fitur Cek Akun Terdaftar')
                input('(Enter) Untuk lanjut')
                tampilkanAkun(False)

            case '2':
                os.system('cls')
                print('============ ADMIN ============')
                print('#Fitur Daftar Akun')
                input('(Enter) Untuk lanjut')
                FormDaftar()
            case '3':
                os.system('cls')
                print('============ ADMIN ============')
                print('#Fitur Hapus Akun')
                input('(Enter) Untuk lanjut')
                tampilkanAkun(True)
            case 'e':
                Fitur_Admin()
            case '0':
                print('Keluar')
                time.sleep(1)
            case _:
                Fitur_Admin()

    def Laporan_transaksi():
        os.system('cls')
        print('============ ADMIN ============')
        print('\n#Fitur Laporan Transaksi')
        input('\n(Enter) Untuk lanjut')
        os.system('cls')
        print('============ ADMIN ============')
        print('\nPeriode:\n1. [ 30 Hari Terakhir ]\n2. [ 7 Hari Terakhir ]')
        try:
            periode = int(input('\nPilih Periode (1/2) : '))
            laporkan_transaksi(periode)
        except:
            print('Input Tidak Valid')
            time.sleep(1)
            Fitur_Admin()
        Fitur_Admin()
    def laporkan_transaksi(periode):
        awal = ''
        akhir = ''
        try:
            df_histori = pd.read_csv('Database/DataTransaksi.csv', parse_dates=['tanggal'])
            df_histori = pd.DataFrame(df_histori)
        except:
            print('Gagal mengambil data')
        try:
            if periode == 1:
                st_periode = '30 Hari'
                akhir = datetime.today() + timedelta(days=1)
                awal = datetime.today() - timedelta(days=30)
            elif periode == 2:
                st_periode = '7 Hari'
                akhir = datetime.today() + timedelta(days=1)
                awal = datetime.today() - timedelta(days=7)
        except:
            print('Gagal melakukan operasi data')
        df_histori = df_histori[
            (df_histori['tanggal'] >= awal)&
            (df_histori['tanggal'] <= akhir)
            ]
        df_gabung = df_histori.groupby('nama_produk').agg({
            'jumlah_kg': 'sum',       # jumlah dijumlahkan
            'total_harga': 'sum'        # harga diambil rata-rata (bisa juga first, last, max, dll)
        }).reset_index()
        os.system('cls')
        print('============ LAPORAN ============')
        print(f'#Periode / {st_periode}')
        df_gabung = df_gabung.to_dict(orient='records')
        try:
            for laporan in df_gabung:
                produk = laporan['nama_produk']
                jumlah = laporan['jumlah_kg']
                total_harga = laporan['total_harga']
                print(f'\n{produk}\nTerjual sebanyak: {jumlah} Kg\nKeuntungan Kotor: {total_harga}')
        except:
            print('Gagal mencari laporan')
            Fitur_Admin()
        input('(Enter) untuk kembali')

    def Histori_transaksi():
        os.system('cls')
        print('============ ADMIN ============')
        print('#Histori Transaksi\n')
        try:
            df_histori = pd.read_csv('Database/DataTransaksi.csv')
            print(df_histori)
        except:
            print('gagal mengambil data')
        input('\n(Enter) Untuk kembali')
        Fitur_Admin()
    def Logout():
        data_logout = {
            "user": [""],
            "password": [""],
            "status": [""],
            "statusLog": [False]
        }
        dtLog = pd.DataFrame(data_logout)
        dtLog.to_csv("DataBase/DataLog.csv", index=False)
        print('LogOut Berhasil')
        time.sleep(2)
        FormMasuk()
    
    def tampilkanAkun(StHapusAkun):
        ModeHapusAkun  = False
        Awal = 0
        while True:
            os.system('cls')
            print('============ AKUN ============\n')
            print(dataframe.iloc[Awal:Awal+4])
            if ModeHapusAkun == True:
                print('#Hapus Akun')
                try:
                    akun = input('\nPilih Akun | e. Kembali :')
                    if akun == 'e':
                        ModeHapusAkun = False
                        raise Exception ('Kembali')
                    else:
                        ModeHapusAkun = False
                        hapus_akun(akun)
                except Exception as e:
                    print(e)
                    print('Gagal Menghapus')
            if StHapusAkun == False:
                if Awal == 0:
                    print('\n1. Untuk selanjutnya | e. Kembali')
                    yHalaman = input("\nPilih: ")
                    Awal = pilihhalaman(yHalaman, Awal)
                else:
                    print('\n0. Untuk sebelumnya | 1. Untuk selanjutnya | e. Kembali')
                    yHalaman = input("\nPilih: ")
                    Awal = pilihhalaman(yHalaman, Awal)
            if StHapusAkun == True:
                if Awal == 0:
                    print('\n1. Untuk selanjutnya | d. Mode Hapus Akun | e. Kembali')
                    yHalaman = input("\nPilih: ")
                    if yHalaman == 'd':
                        ModeHapusAkun = True
                        continue
                    Awal = pilihhalaman(yHalaman, Awal)
                else:
                    print('\n0. Untuk sebelumnya | d. Mode Hapus Akun | 1. Untuk selanjutnya | e. Kembali')
                    yHalaman = input("\nPilih: ")
                    if yHalaman == 'd':
                        ModeHapusAkun = True
                        continue
                    Awal = pilihhalaman(yHalaman, Awal)
    def hapus_akun(akun):
        idx = 0
        for id, x in enumerate(data_dict):
            if x == akun:
                idx = id
        data_baru = pd.DataFrame(data_dict)
        data_baru = data_baru.drop(idx)
        data_baru.to_csv('DataBase/DataPengguna.csv', index=False)
        print("Berhasil dihapus")
        
    def pilihhalaman(x, Awal):
        if x == 'e':
            Kelola_akun()
        elif x == '0':
            if Awal == 0:
                print("Halaman Awal")
                time.sleep(1)
            else:
                Awal -= 4

        elif x == '1':
            if Awal + 4 >= len(data_dict):
                print("Halaman terakhir")
                time.sleep(1)
            else:
                Awal += 4
        return Awal      
    def pilihStatus():
        print('Pilih Status akun yang ingin didaftar\n1. Admin\n2. Kustomer')
        status = str(input('Status :'))
        if status == "1":
            return 'admin'
        if status == "2":
            return 'kustomer'
        else:
            raise ValueError("Terjadi kesalahan!")
    
    def buatStatus(X, Y, Z):
        data_baru = pd.DataFrame({ "username": [X], "password" :[Y], "status": [Z]}, columns=None)
        os.system('cls')
        print("======= Data Anda =======")
        print(data_baru)
        print("\nApakah anda yakin dengan data?")
        input("Enter untuk lanjut")
        gabung = pd.concat([dataframe, data_baru], ignore_index=True)
        gabung.to_csv('DataBase/DataPengguna.csv', index=False)
        os.system('cls')
        print("Data Berhasil Disimpan")
        input("Enter untuk kembali")
        FormFitur(X,Y,Z)

    def tambah_rempah():
        produk_file = 'DataBase/DataProduk.csv'
        rempah_ditemukan = False
        produk_file = 'DataBase/DataProduk.csv'
        index = 0
        os.system('cls')
        print("=== TAMBAH REMPAH ===")
        try:
            with open('DataBase/DataLog.csv', 'r') as f:
                data_log = pd.read_csv(f)
                data_log = data_log.to_dict(orient='records')[0]
                username = data_log['user']
                if not username:
                    print("Tidak ada user login.")
                    input("Enter untuk kembali...")
                    return
        except Exception as e:
            print(e)
            print("File DataLog.csv tidak ditemukan!")
            input("Enter untuk kembali...")
            return
        if os.path.exists(produk_file):
            with open(produk_file, 'r') as f:
                try:
                    data_produk = pd.read_csv(f)
                    data_dict = data_produk.to_dict(orient='records')
                except:
                    data_produk = []
        else:
            data_produk = []
        
        try:
            nama_rempah = input("Masukkan nama rempah: ").lower()
            jumlah = int(input("Masukkan jumlah (kg): "))
            harga = int(input("Masukkan Harga per (kg): Rp."))
            for id, x  in enumerate(data_dict):
                if nama_rempah == x['produk']:
                    rempah_ditemukan = True
                    index = id + 1#id di tabel
                    print('Produk Sudah Ada')
                    print('Merubah Produk yang sudah ada')
                    input('\n(Enter) Untuk lanjut')
                    ubah_rempah2(index, nama_rempah, jumlah, harga)
                else:
                    continue
            if rempah_ditemukan == False:
                index = len(data_dict) + 1
                data_produk = {
                    "kode" : [index],
                    "produk" : [nama_rempah],
                    "stok" : [jumlah],
                    "harga(Kg)" : [harga]
                }
                print('Menambah Produk Baru Berhasil')

        except Exception as e:
            print("Jumlah harus angka!")
            print("Error:", e)
            input("Enter untuk kembali...")
            return
        
        with open(produk_file, 'w') as f:
            data_lama = pd.read_csv(f)
            data_lama = pd.DataFrame(data_lama)
            data_produk = pd.DataFrame(data_produk)
            gabungan = pd.concat(data_lama,data_produk)
            gabungan = pd.DataFrame(gabungan)
            gabungan.to_csv("DataBase/DataProduk.csv", index=False)
        print(f"Rempah '{nama_rempah}' sebanyak {jumlah} kg berhasil ditambahkan.")
        input("\nEnter untuk kembali ke menu...")
    def ubah_rempah2(id,produk,stok,harga):
        try:
            data_lama = pd.read_csv(produk_file, index_col="kode")

            # pastikan index benar
            if id not in data_lama.index:
                print("Kode tidak ditemukan!")
                return

            data_lama.loc[id, "produk"] = produk
            data_lama.loc[id, "stok"] = stok
            data_lama.loc[id, "harga(Kg)"] = harga
            print(data_lama)
            data_lama = pd.DataFrame(data_lama)
            data_lama.to_csv(produk_file, index=True)
            input('(Enter) Untuk lanjut')
            Fitur_Admin()
        except Exception as e:
            print(e)
            
    def ubah_rempah():
        try:
            rempah_ditemukan = False
            produk_file = 'DataBase/DataProduk.csv'
            os.system('cls')
            print("=== UBAH REMPAH ===")
            data_log = pd.read_csv("DataBase/DataLog.csv")
            data_log = pd.DataFrame(data_log)
            username = data_log.to_dict(orient="records")[0]
            username = username['user']      
            data_produk = pd.read_csv(produk_file, index_col="kode")
            data_produk = pd.DataFrame(data_produk)
            data_dict = data_produk.to_dict(orient="records")
        except Exception as e:
            print(e)
        print(username)
        print(data_produk)
        #
        nama_rempah = input("\nMasukkan nama rempah yang ingin diubah: ").lower()
        #mencari id
        for id, x  in enumerate(data_dict):
            if nama_rempah == x['produk']:
                jumlah = int(input("Ubah Stok (kg): "))
                harga = int(input("Ubah Harga (kg): Rp."))
                rempah_ditemukan = True
                index = id + 1 #id di tabel
                print('Produk ditemukan')
                input('\n(Enter) Untuk lanjut')
                ubah_rempah2(index, nama_rempah, jumlah, harga)
                print(f"Rempah '{nama_rempah}' berhasil diperbarui menjadi {jumlah} kg.")
        if not rempah_ditemukan:
            print("Rempah tidak ditemukan!")
        
        input("Enter untuk kembali...")
    def hapus_rempah2(idx):
        try:
            data_lama = pd.read_csv(produk_file, index_col="kode")

            # pastikan index benar
            if idx not in data_lama.index:
                print("Kode tidak ditemukan!")
                return

            data_lama.drop(idx, inplace=True)

            print('Data Sekarang\n', data_lama)
            data_lama.to_csv(produk_file, index=True)
            input('(Enter) Untuk lanjut')
        except Exception as e:
            print(e)
    def hapus_rempah():
        rempah_ditemukan = False
        try:
            produk_file = 'DataBase/DataProduk.csv'
            os.system('cls')
            print("=== HAPUS REMPAH ===")
            data_log = pd.read_csv("DataBase/DataLog.csv")
            data_log = pd.DataFrame(data_log)
            username = data_log.to_dict(orient="records")[0]
            username = username['user']      
            data_produk = pd.read_csv(produk_file, index_col="kode")
            data_produk = pd.DataFrame(data_produk)
            data_dict = data_produk.to_dict(orient="records")
        except Exception as e:
            print(e)
        
        print(username)
        print(data_produk)
        nama_rempah = input("\nMasukkan nama rempah yang ingin dihapus: ").lower()
        for id, x  in enumerate(data_dict):
            if nama_rempah == x['produk']:
                rempah_ditemukan = True
                index = id + 1 #id di tabel
                print('Produk ditemukan')
                input('\n(Enter) Untuk lanjut')
                hapus_rempah2(index)
                print(f"Rempah berhasil dihapus")
                time.sleep(1)
                
        if not rempah_ditemukan:
            print("Rempah tidak ditemukan!")
        
        if not os.path.exists(produk_file):
            print("Belum ada data produk!")
            input("Enter untuk kembali...")
            return
        input("Enter untuk kembali...")

    def FormMasuk():
        Aplikasi_Jalan = True 
        os.system('cls')
        print('============ DhanaRasa ============')
        print("\n(1)Login\n(0)Daftar\n(e)Berhenti")
        verif = str(input('\nPilih: '))
        while Aplikasi_Jalan == True:
            if verif == '1':
                FormLogin()
                break
            elif verif == '0':
                FormDaftarKustomer()
                break
            elif verif == 'e':
                FormBerhenti()
                break
    FormMasuk()
AppMain()