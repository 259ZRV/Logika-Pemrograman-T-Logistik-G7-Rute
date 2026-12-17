kota = ["Bandung", "Jakarta", "Solo", "Malang", "Surabaya"]
jarak = [[  0, 156, 459, 773, 704],
         [156,   0, 542, 856, 786],
         [459, 542,   0, 329, 260],
         [773, 856, 329,   0,  95],
         [704, 786, 260,  95,   0]]

# permintaan suku cadang motor (ton/minggu), pembulatan ke atas per kota
permintaan = [26, 111, 6, 9, 31]

param_nama = ["Konsumsi BBM", "Harga BBM", "Kecepatan rata-rata",
              "Batas jam mengemudi per hari", "Istirahat setiap",
              "Lama istirahat", "Tarif sopir per hari"]
param_satuan = ["km/liter", "Rp/liter", "km/jam", "jam", "jam mengemudi",
                "jam", "Rp/hari"]
param = [7.0, 6800, 50.0, 8.0, 4.0, 0.5, 200000]
param_min = [1.0, 1000, 10.0, 1.0, 0.5, 0.0, 0]
param_maks = [30.0, 50000, 120.0, 12.0, 12.0, 2.0, 5000000]

konsumsi = param[0]
harga_bbm = param[1]
kecepatan = param[2]
batas_jam = param[3]
interval = param[4]
lama_ist = param[5]
tarif_sopir = param[6]

armada = [["Pickup box", 13.0, 1.5],
          ["Truk engkel (CDE)", 9.5, 2.5],
          ["Truk double (CDD)", 7.0, 5.5],
          ["Fuso", 6.0, 10],
          ["Tronton", 3.5, 20]]

JAM_MULAI = 7.0        
EPS = 0.0001           
INF = 999999999        

rute_terakhir = []     
riwayat = []           

menu = ["Tampilkan matriks jarak",
        "Tambah kota baru",
        "Hapus kota",
        "Ubah jarak satu ruas",
        "Audit data jarak",
        "Hitung total jarak satu rute",
        "Cari kota terdekat dan terjauh",
        "Estimasi biaya bahan bakar",
        "Jadwal perjalanan (rute terakhir)",
        "Optimasi rute multi-stop",
        "Jalur terpendek & jalan tertutup",
        "Penentu lokasi hub gudang",
        "Rencana pengiriman armada",
        "Pengaturan kendaraan & permintaan",
        "Riwayat & statistik"]

kelompok = [["DATA", 1, 5], ["ANALISIS RUTE", 6, 11], ["PERENCANAAN", 12, 13], ["SISTEM", 14, 15]]
hitung_menu = [0] * (len(menu) + 1)     

jalan = True
while jalan:
    n = len(kota)
    lebar_nama = 0
    for i in range(n):
        if len(kota[i]) > lebar_nama:
            lebar_nama = len(kota[i])

    print()
    print("╔" + "═" * 60 + "╗")
    print("║" + "R U T E".center(60) + "║")
    print("║" + "Sistem Perencana Rute Distribusi Antar-Kota".center(60) + "║")
    print("╠" + "═" * 60 + "╣")
    teks_status = f" Kota: {n}   Rute tersimpan: "
    if len(rute_terakhir) == 0:
        teks_status += "belum ada"
    else:
        teks_status += f"{len(rute_terakhir)} titik"
    teks_status += f"   Aktivitas: {len(riwayat)}"
    print("║" + teks_status.ljust(60) + "║")
    print("╠" + "═" * 60 + "╣")
    for g in kelompok:
        print("║" + f" [{g[0]}]".ljust(60) + "║")
        for i in range(g[1] - 1, g[2]):
            print("║" + f"   {i + 1:>2}. {menu[i]}".ljust(60) + "║")
    print("║" + "  0. Keluar".ljust(60) + "║")
    print("╚" + "═" * 60 + "╝")

    pilih = input("Pilih menu (0-15): ").strip()
    if not pilih.isdecimal():
        print("  ! Masukan harus berupa angka 0 sampai 15.")
        continue
    if int(pilih) > 15:
        print("  ! Nomor menu tidak tersedia. Pilih 0 sampai 15.")
        continue
    pilih = int(pilih)
    hitung_menu[pilih] += 1

    if pilih == 0:
        print()
        print("  RINGKASAN SESI")
        print("  " + "─" * 40)
        print(f"  Jumlah aktivitas tercatat : {len(riwayat)}")
        terbanyak = 1
        for i in range(1, 16):
            if hitung_menu[i] > hitung_menu[terbanyak]:
                terbanyak = i
        if hitung_menu[terbanyak] > 0:
            print(f"  Menu paling sering dipakai: {menu[terbanyak - 1]} ({hitung_menu[terbanyak]}x)")
        print("  Terima kasih. Program selesai.")
        jalan = False

    elif pilih == 1:
        lebar_sel = 4
        for i in range(n):
            for j in range(n):
                if len(str(jarak[i][j])) > lebar_sel:
                    lebar_sel = len(str(jarak[i][j]))
        lebar_sel += 2
        lebar_garis = lebar_nama + 6 + lebar_sel * n

        print()
        print("  MATRIKS JARAK ANTAR-KOTA (kilometer)")
        print("  " + "─" * lebar_garis)
        baris = " " * (lebar_nama + 6)
        for j in range(n):
            baris += str(j + 1).rjust(lebar_sel)
        print("  " + baris)
        print("  " + "─" * lebar_garis)
        for i in range(n):
            baris = f"{i + 1:>2}. {kota[i]:<{lebar_nama}}  "
            for j in range(n):
                if i == j:
                    baris += "-".rjust(lebar_sel)
                else:
                    baris += str(jarak[i][j]).rjust(lebar_sel)
            print("  " + baris)
        print("  " + "─" * lebar_garis)

        ia, ja = 0, 1
        ib, jb = 0, 1
        for i in range(n):
            for j in range(i + 1, n):
                if jarak[i][j] < jarak[ia][ja]:
                    ia, ja = i, j
                if jarak[i][j] > jarak[ib][jb]:
                    ib, jb = i, j
        print(f"  Jumlah ruas        : {n * (n - 1) // 2}")
        print(f"  Ruas terpendek     : {kota[ia]} - {kota[ja]} ({jarak[ia][ja]} km)")
        print(f"  Ruas terpanjang    : {kota[ib]} - {kota[jb]} ({jarak[ib][jb]} km)")
        riwayat.append([len(riwayat) + 1, "Tampil matriks", f"{n} kota, {n * (n - 1) // 2} ruas"])

    elif pilih == 2:
        print()
        print("  TAMBAH KOTA BARU")
        batal = False
        nama = ""
        if n >= 12:
            print("  ! Daftar sudah penuh (maksimal 12 kota). Hapus salah satu lewat menu 3.")
            batal = True
        while nama == "" and not batal:
            teks = input("  Nama kota baru (0 = batal): ").strip()
            ada = False
            for i in range(n):
                if kota[i].lower() == teks.lower():
                    ada = True
            if teks == "0":
                batal = True
            elif teks == "":
                print("  ! Nama kota tidak boleh kosong.")
            elif len(teks) > 20:
                print("  ! Nama terlalu panjang (maksimal 20 karakter).")
            elif ada:
                print("  ! Kota itu sudah ada di daftar.")
            else:
                nama = teks

        jarak_baru = []
        if not batal:
            print("  Masukkan jarak (km, bilangan bulat positif). Ketik 0 untuk batal.")
            for i in range(n):
                if not batal:
                    while True:
                        teks = input(f"  Jarak {nama} ke {kota[i]}: ").strip()
                        if teks == "0":
                            batal = True
                            break
                        if teks.isdecimal():
                            jarak_baru.append(int(teks))
                            break
                        print("  ! Jarak harus bilangan bulat positif (km).")

        permintaan_baru = 0
        if not batal:
            while True:
                teks = input(f"  Permintaan {nama} (ton/minggu, 0 = nol): ").strip()
                if teks.isdecimal():
                    permintaan_baru = int(teks)
                    break
                print("  ! Masukkan bilangan bulat tidak negatif.")

        if not batal:
            for i in range(n):
                jarak[i].append(jarak_baru[i])
            jarak_baru.append(0)
            jarak.append(jarak_baru)
            kota.append(nama)
            permintaan.append(permintaan_baru)
            print()
            print(f"  Kota '{nama}' ditambahkan sebagai nomor {n + 1}. Total kota sekarang: {n + 1}.")
            print("  Saran: jalankan menu 5 (Audit data jarak) untuk memeriksa konsistensi data baru.")
            riwayat.append([len(riwayat) + 1, "Tambah kota", nama])
        else:
            print("  Dibatalkan, data tidak berubah.")

    elif pilih == 3:
        print()
        print("  HAPUS KOTA")
        if n <= 3:
            print("  ! Minimal harus tersisa 3 kota, penghapusan ditolak.")
        else:
            for i in range(n):
                print(f"   {i + 1}. {kota[i]}")
            h = -1
            while h == -1:
                teks = input("  Kota yang dihapus (nomor, 0 = batal): ").strip()
                if teks == "0":
                    h = -2
                elif teks.isdecimal() and int(teks) >= 1 and int(teks) <= n:
                    h = int(teks) - 1
                else:
                    print(f"  ! Pilih nomor 1 sampai {n}.")
            yakin = ""
            while h >= 0 and yakin != "y" and yakin != "n":
                yakin = input(f"  Yakin hapus {kota[h]}? (y/n): ").strip().lower()
                if yakin != "y" and yakin != "n":
                    print("  ! Jawab dengan y atau n.")
            if yakin == "y":
                nama = kota.pop(h)
                permintaan.pop(h)
                jarak.pop(h)                  
                for i in range(len(jarak)):
                    jarak[i].pop(h)           
                rute_terakhir = []            
                print(f"  Kota {nama} dihapus. Rute tersimpan dikosongkan.")
                riwayat.append([len(riwayat) + 1, "Hapus kota", nama])
            else:
                print("  Dibatalkan, data tidak berubah.")

    elif pilih == 4:
        print()
        print("  UBAH JARAK SATU RUAS")
        for i in range(n):
            print(f"   {i + 1}. {kota[i]}")
        batal = False
        a = -1
        b = -1
        while a == -1 and not batal:
            mentah = input("  Ruas yang diubah (dua nomor kota, contoh 1 2, 0 = batal): ").strip()
            bag = mentah.replace(",", " ").split()
            pesan = ""
            if mentah == "0":
                batal = True
            elif len(bag) != 2:
                pesan = "Masukkan tepat dua nomor kota."
            elif not bag[0].isdecimal() or not bag[1].isdecimal():
                pesan = "Masukan harus berupa angka."
            elif int(bag[0]) < 1 or int(bag[0]) > n or int(bag[1]) < 1 or int(bag[1]) > n:
                pesan = f"Nomor kota harus 1 sampai {n}."
            elif int(bag[0]) == int(bag[1]):
                pesan = "Kedua kota harus berbeda."
            else:
                a = int(bag[0]) - 1
                b = int(bag[1]) - 1
            if pesan != "":
                print("  ! " + pesan)

        baru = -1
        if not batal:
            print(f"  Jarak {kota[a]} - {kota[b]} saat ini: {jarak[a][b]} km")
            while baru == -1 and not batal:
                teks = input("  Jarak baru (km, 0 = batal): ").strip()
                if teks == "0":
                    batal = True
                elif teks.isdecimal():
                    baru = int(teks)
                else:
                    print("  ! Jarak harus bilangan bulat positif (km).")

        if not batal:
            lama = jarak[a][b]
            jarak[a][b] = baru
            jarak[b][a] = baru        
            print(f"  Berhasil: {kota[a]} - {kota[b]} diubah dari {lama} km menjadi {baru} km.")
          
            for k in range(n):
                if k != a and k != b:
                    if jarak[a][k] + jarak[k][b] < baru:
                        print(f"  Peringatan: lewat {kota[k]} lebih pendek ({jarak[a][k]} + {jarak[k][b]} = {jarak[a][k] + jarak[k][b]} km).")
            riwayat.append([len(riwayat) + 1, "Ubah jarak", f"{kota[a]} - {kota[b]}: {lama} -> {baru} km"])
        else:
            print("  Dibatalkan, data tidak berubah.")

    elif pilih == 5:
        print()
        print("  AUDIT DATA JARAK")
        print("  " + "─" * 60)
        lulus = 0

        persegi = len(jarak) == n and len(permintaan) == n
        for i in range(len(jarak)):
            if len(jarak[i]) != n:
                persegi = False
        if persegi:
            lulus += 1
            print(f"  [OK] 1. Matriks berbentuk persegi {n} x {n}, data kota dan permintaan sinkron.")
        else:
            print("  [!]  1. Ukuran matriks atau daftar kota tidak sinkron.")

        # 2. diagonal harus nol
        diagonal_salah = []
        for i in range(n):
            if jarak[i][i] != 0:
                diagonal_salah.append(i)
        if len(diagonal_salah) == 0:
            lulus += 1
            print("  [OK] 2. Seluruh diagonal bernilai nol.")
        else:
            print(f"  [!]  2. Diagonal tidak nol pada {len(diagonal_salah)} kota.")

        asimetris = []
        for i in range(n):
            for j in range(i + 1, n):
                if jarak[i][j] != jarak[j][i]:
                    asimetris.append([i, j])
        if len(asimetris) == 0:
            lulus += 1
            print("  [OK] 3. Matriks simetris (jarak A-B sama dengan B-A).")
        else:
            print(f"  [!]  3. Ditemukan {len(asimetris)} pasangan tidak simetris:")
            for p in asimetris:
                print(f"          {kota[p[0]]} - {kota[p[1]]}: {jarak[p[0]][p[1]]} km  vs  {jarak[p[1]][p[0]]} km")

        nol_atau_negatif = 0
        for i in range(n):
            for j in range(n):
                if i != j and jarak[i][j] <= 0:
                    nol_atau_negatif += 1
        if nol_atau_negatif == 0:
            lulus += 1
            print("  [OK] 4. Seluruh jarak antar-kota bernilai positif.")
        else:
            print(f"  [!]  4. Ada {nol_atau_negatif} sel antar-kota yang nol atau negatif.")

        anomali = []
        for i in range(n):
            for j in range(i + 1, n):
                via = -1
                terbaik = jarak[i][j]
                for k in range(n):
                    if k != i and k != j:
                        if jarak[i][k] + jarak[k][j] < terbaik:
                            terbaik = jarak[i][k] + jarak[k][j]
                            via = k
                if via != -1:
                    anomali.append([i, j, via, terbaik])
        if len(anomali) == 0:
            lulus += 1
            print("  [OK] 5. Tidak ada rute transit yang lebih pendek dari rute langsung.")
        else:
            print(f"  [!]  5. Ditemukan {len(anomali)} ruas yang rute transitnya lebih pendek:")
            for p in anomali:
                selisih = jarak[p[0]][p[1]] - p[3]
                print(f"          {kota[p[0]]} - {kota[p[1]]}: langsung {jarak[p[0]][p[1]]} km, lewat {kota[p[2]]} {p[3]} km (hemat {selisih} km)")

        print("  " + "─" * 60)
        print(f"  Hasil audit: {lulus} dari 5 pemeriksaan lulus.")
        if len(anomali) > 0:
            print("  Catatan: ruas pada butir 5 belum tentu salah. Jarak langsung bisa saja mengikuti")
            print("  jalan arteri yang berbeda, tetapi untuk perencanaan rute, pakai menu 11 agar")
            print("  jalur transit yang lebih pendek ikut dipertimbangkan.")
        riwayat.append([len(riwayat) + 1, "Audit data", f"{lulus}/5 lulus, {len(anomali)} anomali transit"])

