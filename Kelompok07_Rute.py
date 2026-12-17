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

 elif pilih == 6:
        print()
        print("  HITUNG TOTAL JARAK SATU RUTE")
        for i in range(n):
            print(f"   {i + 1}. {kota[i]}")
        print("  Ketik urutan kota dengan nomor, dipisah spasi. Contoh: 1 3 4")

        rute = []
        while True:
            mentah = input("  Rute (0 = batal): ").strip()
            if mentah == "0":
                rute = []
                break
            bagian = mentah.replace(",", " ").split()
            pesan = ""
            if len(bagian) < 2:
                pesan = "Rute minimal terdiri dari 2 kota."
            for b in bagian:
                if pesan == "":
                    if not b.isdecimal():
                        pesan = f"'{b}' bukan angka."
                    elif int(b) < 1 or int(b) > n:
                        pesan = f"Nomor {b} di luar daftar (1 sampai {n})."
            if pesan == "":
                for i in range(len(bagian) - 1):
                    if int(bagian[i]) == int(bagian[i + 1]):
                        pesan = "Dua kota yang berurutan tidak boleh sama."
            if pesan == "":
                for b in bagian:
                    rute.append(int(b) - 1)
                break
            print("  ! " + pesan)

        if len(rute) >= 2:
            total = 0
            terpanjang = 0
            for i in range(len(rute) - 1):
                km = jarak[rute[i]][rute[i + 1]]
                total += km
                if km > jarak[rute[terpanjang]][rute[terpanjang + 1]]:
                    terpanjang = i

            print()
            print(f"  {'No':<4}{'Dari':<{lebar_nama + 2}}{'Ke':<{lebar_nama + 2}}{'Jarak':>8}{'Kumulatif':>11}   Proporsi")
            print("  " + "─" * (4 + (lebar_nama + 2) * 2 + 8 + 11 + 3 + 30))
            kumulatif = 0
            for i in range(len(rute) - 1):
                a = rute[i]
                b = rute[i + 1]
                km = jarak[a][b]
                kumulatif += km
                panjang = int(km / total * 30)
                if panjang < 1:
                    panjang = 1
                print(f"  {i + 1:<4}{kota[a]:<{lebar_nama + 2}}{kota[b]:<{lebar_nama + 2}}{km:>8}{kumulatif:>11}   {'█' * panjang}")
            print("  " + "─" * (4 + (lebar_nama + 2) * 2 + 8 + 11 + 3 + 30))

            liter = total / konsumsi
            biaya = liter * harga_bbm
            waktu = total / kecepatan
            a = rute[terpanjang]
            b = rute[terpanjang + 1]
            print(f"  Total jarak          : {total} km")
            print(f"  Ruas terpanjang      : {kota[a]} - {kota[b]} ({jarak[a][b]} km)")
            print(f"  Waktu mengemudi      : {str(round(waktu, 1)).replace('.', ',')} jam (kecepatan {kecepatan:g} km/jam)")
            print(f"  Kebutuhan BBM        : {str(round(liter, 1)).replace('.', ',')} liter")
            print(f"  Estimasi biaya BBM   : Rp {int(round(biaya)):,}".replace(",", "."))

            rute_terakhir = []
            teks_rute = ""
            for i in range(len(rute)):
                rute_terakhir.append(rute[i])
                if i > 0:
                    teks_rute += " → "
                teks_rute += kota[rute[i]]
            print()
            print("  Rute disimpan untuk menu 9 (jadwal dan biaya).")
            riwayat.append([len(riwayat) + 1, "Hitung rute", f"{teks_rute} = {total} km"])
        else:
            print("  Dibatalkan.")

    elif pilih == 7:
        print()
        print("  CARI KOTA TERDEKAT DAN TERJAUH")
        for i in range(n):
            print(f"   {i + 1}. {kota[i]}")
        asal = -1
        while asal == -1:
            teks = input("  Kota asal (nomor, 0 = batal): ").strip()
            if teks == "0":
                asal = -2
            elif teks.isdecimal() and int(teks) >= 1 and int(teks) <= n:
                asal = int(teks) - 1
            else:
                print(f"  ! Pilih nomor 1 sampai {n}.")

        if asal >= 0:
            urut = []
            for j in range(n):
                if j != asal:
                    urut.append(j)
            for i in range(len(urut) - 1):
                terkecil = i
                for j in range(i + 1, len(urut)):
                    if jarak[asal][urut[j]] < jarak[asal][urut[terkecil]]:
                        terkecil = j
                sementara = urut[i]
                urut[i] = urut[terkecil]
                urut[terkecil] = sementara

            terjauh_km = jarak[asal][urut[len(urut) - 1]]
            jumlah = 0
            print()
            print(f"  Peringkat jarak dari {kota[asal]}")
            print("  " + "─" * (lebar_nama + 52))
            for r in range(len(urut)):
                j = urut[r]
                km = jarak[asal][j]
                jumlah += km
                panjang = 1
                if terjauh_km > 0:
                    panjang = int(km / terjauh_km * 30)
                if panjang < 1:
                    panjang = 1
                label = ""
                if r == 0:
                    label = "  ◄ terdekat"
                if r == len(urut) - 1:
                    label = "  ◄ terjauh"
                print(f"  {r + 1:>2}. {kota[j]:<{lebar_nama + 2}}{km:>6} km  {'█' * panjang}{label}")
            print("  " + "─" * (lebar_nama + 52))
            print(f"  Terdekat   : {kota[urut[0]]} ({jarak[asal][urut[0]]} km)")
            print(f"  Terjauh    : {kota[urut[len(urut) - 1]]} ({terjauh_km} km)")
            print(f"  Rata-rata  : {str(round(jumlah / len(urut), 1)).replace('.', ',')} km ke kota lain")
            riwayat.append([len(riwayat) + 1, "Kota terdekat", f"dari {kota[asal]}: terdekat {kota[urut[0]]} ({jarak[asal][urut[0]]} km)"])
        else:
            print("  Dibatalkan.")

    elif pilih == 8:
        print()
        print("  ESTIMASI BIAYA BAHAN BAKAR")
        km = 0
        if len(rute_terakhir) >= 2:
            for i in range(len(rute_terakhir) - 1):
                km += jarak[rute_terakhir[i]][rute_terakhir[i + 1]]
            print(f"  Rute tersimpan berjarak {km} km. Tekan Enter untuk memakainya.")
        selesai = False
        while not selesai:
            teks = input("  Jarak tempuh (km, 0 = batal): ").strip()
            if teks == "" and km > 0:
                selesai = True
            elif teks == "0":
                km = 0
                selesai = True
            elif teks.isdecimal() and int(teks) <= 100000:
                km = int(teks)
                selesai = True
            else:
                print("  ! Jarak harus bilangan bulat 1 sampai 100000.")

        if km > 0:
            print()
            print(f"  {'Kendaraan':<20}{'km/liter':>9}{'Liter':>9}{'Biaya BBM':>16}{'per km':>10}")
            print("  " + "─" * 64)
            hemat = 0
            for i in range(len(armada)):
                liter = km / armada[i][1]
                biaya = liter * harga_bbm
                teks_biaya = f"Rp {int(round(biaya)):,}".replace(",", ".")
                teks_per = f"Rp {int(round(biaya / km)):,}".replace(",", ".")
                teks_liter = str(round(liter, 1)).replace(".", ",")
                print(f"  {armada[i][0]:<20}{(f'{armada[i][1]:g}').replace('.', ','):>9}{teks_liter:>9}{teks_biaya:>16}{teks_per:>10}")
                if armada[i][1] > armada[hemat][1]:
                    hemat = i
            print("  " + "─" * 64)
            print(f"  Paling irit per perjalanan: {armada[hemat][0]} (belum memperhitungkan kapasitas muatan)")
            riwayat.append([len(riwayat) + 1, "Estimasi BBM", f"{km} km"])
        else:
            print("  Dibatalkan.")

    elif pilih == 9:
        print()
        print("  JADWAL DAN BIAYA PERJALANAN")
        if len(rute_terakhir) < 2:
            print("  Belum ada rute tersimpan. Jalankan menu 6 atau menu 10 terlebih dahulu.")
        else:
            teks_rute = ""
            for i in range(len(rute_terakhir)):
                if i > 0:
                    teks_rute += " → "
                teks_rute += kota[rute_terakhir[i]]
            print(f"  Rute: {teks_rute}")
            print(f"  Aturan: berangkat {int(JAM_MULAI):02d}:00, maksimal {batas_jam:g} jam mengemudi per hari,")
            print(f"          istirahat {int(round(lama_ist * 60))} menit setiap {interval:g} jam mengemudi, kecepatan {kecepatan:g} km/jam.")

            hari = 1
            jam_hari = 0.0          
            jam_sejak = 0.0         
            jam_dinding = JAM_MULAI
            jadwal = []             
            total_km = 0
            total_kemudi = 0.0
            jml_istirahat = 0
            for i in range(len(rute_terakhir) - 1):
                a = rute_terakhir[i]
                b = rute_terakhir[i + 1]
                sisa_km = jarak[a][b] * 1.0
                total_km += jarak[a][b]
                bagian = 0
                while sisa_km > EPS:
                    sisa_hari = batas_jam - jam_hari
                    sisa_ist = interval - jam_sejak
                    if sisa_hari <= EPS:
                        jadwal.append([hari, jam_dinding, jam_dinding, 2, "Bermalam", 0])
                        hari += 1
                        jam_hari = 0.0
                        jam_sejak = 0.0
                        jam_dinding = JAM_MULAI
                    elif sisa_ist <= EPS:
                        jadwal.append([hari, jam_dinding, jam_dinding + lama_ist, 1, "Istirahat", 0])
                        jam_dinding += lama_ist
                        jam_sejak = 0.0
                        jml_istirahat += 1
                    else:
                        jam_butuh = sisa_km / kecepatan
                        jam_bisa = sisa_hari
                        if sisa_ist < jam_bisa:
                            jam_bisa = sisa_ist
                        tiba = jam_butuh <= jam_bisa
                        if tiba:
                            tempuh_jam = jam_butuh
                        else:
                            tempuh_jam = jam_bisa
                        tempuh_km = tempuh_jam * kecepatan
                        bagian += 1
                        label = kota[a] + " → " + kota[b]
                        if bagian > 1:
                            label += " (lanjutan)"
                        if tiba:
                            label += " [tiba]"
                        jadwal.append([hari, jam_dinding, jam_dinding + tempuh_jam, 0, label, tempuh_km])
                        jam_dinding += tempuh_jam
                        jam_hari += tempuh_jam
                        jam_sejak += tempuh_jam
                        total_kemudi += tempuh_jam
                        sisa_km -= tempuh_km

            lebar_label = lebar_nama * 2 + 25
            for r in range(len(jadwal)):
                if r == 0 or jadwal[r][0] != jadwal[r - 1][0]:
                    print()
                    print(f"  HARI {jadwal[r][0]}")
                    print("  " + "─" * (lebar_label + 22))
                waktu = ["", ""]
                for k in range(2):
                    menit = int(round(jadwal[r][1 + k] * 60))
                    waktu[k] = f"{(menit // 60) % 24:02d}:{menit % 60:02d}"
                if jadwal[r][3] == 0:
                    print(f"  {waktu[0]} - {waktu[1]}   {jadwal[r][4]:<{lebar_label}}{int(round(jadwal[r][5])):>5} km")
                elif jadwal[r][3] == 1:
                    print(f"  {waktu[0]} - {waktu[1]}   Istirahat {int(round(lama_ist * 60))} menit")
                else:
                    print(f"  {waktu[0]}           Bermalam (batas jam mengemudi harian tercapai)")
            print("  " + "─" * (lebar_label + 22))

            liter = total_km / konsumsi
            biaya_bbm = liter * harga_bbm
            biaya_sopir = hari * tarif_sopir
            biaya_total = biaya_bbm + biaya_sopir
            menit_tiba = int(round(jam_dinding * 60))
            print()
            print(f"  Tiba di {kota[rute_terakhir[len(rute_terakhir) - 1]]}: hari ke-{hari} pukul {(menit_tiba // 60) % 24:02d}:{menit_tiba % 60:02d}")
            print(f"  Total jarak        : {total_km} km")
            print(f"  Waktu mengemudi    : {str(round(total_kemudi, 1)).replace('.', ',')} jam, {jml_istirahat} kali istirahat, {hari} hari kerja")
            print(f"  Kebutuhan BBM      : {str(round(liter, 1)).replace('.', ',')} liter")
            print(f"  Biaya BBM          : Rp {int(round(biaya_bbm)):,}".replace(",", "."))
            print(f"  Biaya sopir        : Rp {int(round(biaya_sopir)):,}  ({hari} hari)".replace(",", "."))
            print(f"  TOTAL BIAYA        : Rp {int(round(biaya_total)):,}".replace(",", "."))
            print(f"  Biaya per km       : Rp {int(round(biaya_total / total_km)):,}".replace(",", "."))
            teks_total = f"{int(round(biaya_total)):,}".replace(",", ".")
            riwayat.append([len(riwayat) + 1, "Jadwal perjalanan", f"{total_km} km, {hari} hari, total Rp {teks_total}"])

elif pilih == 10:
        print()
        print("  OPTIMASI RUTE MULTI-STOP")
        print("  Membandingkan tiga cara menyusun rute: urutan input, kota terdekat berikutnya,")
        print("  dan mencoba seluruh kemungkinan urutan (hasil terbaik pasti).")
        for i in range(n):
            print(f"   {i + 1}. {kota[i]}")

        batal = False
        asal = -1
        while asal == -1 and not batal:
            teks = input("  Kota asal (nomor, 0 = batal): ").strip()
            if teks == "0":
                batal = True
            elif teks.isdecimal() and int(teks) >= 1 and int(teks) <= n:
                asal = int(teks) - 1
            else:
                print(f"  ! Pilih nomor 1 sampai {n}.")

        stops = []
        while len(stops) == 0 and not batal:
            mentah = input("  Kota yang dikunjungi (nomor dipisah spasi, 0 = batal): ").strip()
            if mentah == "0":
                batal = True
            else:
                bagian = mentah.replace(",", " ").split()
                pesan = ""
                if len(bagian) < 1:
                    pesan = "Isi minimal satu kota tujuan."
                elif len(bagian) > 8:
                    pesan = "Maksimal 8 kota tujuan."
                for b in bagian:
                    if pesan == "":
                        if not b.isdecimal():
                            pesan = f"'{b}' bukan angka."
                        elif int(b) < 1 or int(b) > n:
                            pesan = f"Nomor {b} di luar daftar (1 sampai {n})."
                        elif int(b) - 1 == asal:
                            pesan = "Kota asal tidak perlu dimasukkan lagi."
                if pesan == "":
                    for i in range(len(bagian)):
                        for j in range(i + 1, len(bagian)):
                            if int(bagian[i]) == int(bagian[j]):
                                pesan = "Ada kota yang dimasukkan dua kali."
                if pesan == "":
                    for b in bagian:
                        stops.append(int(b) - 1)
                else:
                    print("  ! " + pesan)

        kembali = False
        if not batal:
            while True:
                jwb = input("  Kembali ke kota asal di akhir perjalanan? (y/n): ").strip().lower()
                if jwb == "y":
                    kembali = True
                    break
                if jwb == "n":
                    break
                print("  ! Jawab dengan y atau n.")

        if not batal:
            m = len(stops)

            seq_input = [asal]
            for s in stops:
                seq_input.append(s)
            if kembali:
                seq_input.append(asal)

            dikunjungi = []
            for k in range(m):
                dikunjungi.append(False)
            seq_nn = [asal]
            sekarang = asal
            for langkah in range(m):
                terdekat = -1
                for k in range(m):
                    if not dikunjungi[k]:
                        if terdekat == -1 or jarak[sekarang][stops[k]] < jarak[sekarang][stops[terdekat]]:
                            terdekat = k
                dikunjungi[terdekat] = True
                sekarang = stops[terdekat]
                seq_nn.append(sekarang)
            if kembali:
                seq_nn.append(asal)

            pos = []
            for k in range(m):
                pos.append(k)
            terbaik = INF
            terburuk = 0
            pos_terbaik = []
            jumlah_uji = 0
            while True:
                total = jarak[asal][stops[pos[0]]]
                for k in range(m - 1):
                    total += jarak[stops[pos[k]]][stops[pos[k + 1]]]
                if kembali:
                    total += jarak[stops[pos[m - 1]]][asal]
                jumlah_uji += 1
                if total < terbaik:
                    terbaik = total
                    pos_terbaik = []
                    for k in range(m):
                        pos_terbaik.append(pos[k])
                if total > terburuk:
                    terburuk = total
                k = m - 2
                while k >= 0 and pos[k] > pos[k + 1]:
                    k -= 1
                if k < 0:
                    break
                l = m - 1
                while pos[l] < pos[k]:
                    l -= 1
                sementara = pos[k]
                pos[k] = pos[l]
                pos[l] = sementara
                kiri = k + 1
                kanan = m - 1
                while kiri < kanan:
                    sementara = pos[kiri]
                    pos[kiri] = pos[kanan]
                    pos[kanan] = sementara
                    kiri += 1
                    kanan -= 1
            seq_opt = [asal]
            for k in range(m):
                seq_opt.append(stops[pos_terbaik[k]])
            if kembali:
                seq_opt.append(asal)

            semua_seq = [seq_input, seq_nn, seq_opt]
            nama_metode = ["Urutan input", "Kota terdekat berikutnya", "Optimum (semua urutan)"]
            totals = [0, 0, 0]
            teks_seq = ["", "", ""]
            for t in range(3):
                for i in range(len(semua_seq[t])):
                    if i > 0:
                        totals[t] += jarak[semua_seq[t][i - 1]][semua_seq[t][i]]
                        teks_seq[t] += " → "
                    teks_seq[t] += kota[semua_seq[t][i]]

            print()
            print(f"  {'Metode':<28}{'Total km':>10}{'Biaya BBM':>18}{'Selisih':>10}")
            print("  " + "─" * 66)
            for t in range(3):
                biaya = totals[t] / konsumsi * harga_bbm
                selisih = totals[t] - totals[2]
                teks_biaya = f"Rp {int(round(biaya)):,}".replace(",", ".")
                print(f"  {t + 1}. {nama_metode[t]:<25}{totals[t]:>10}{teks_biaya:>18}{'+' + str(selisih) if selisih > 0 else '-':>10}")
                print(f"     {teks_seq[t]}")
            print("  " + "─" * 66)
            print(f"  Kombinasi urutan diuji : {jumlah_uji}")
            print(f"  Urutan terburuk        : {terburuk} km")
            hemat = totals[0] - totals[2]
            if hemat > 0:
                print(f"  Penghematan optimum terhadap urutan input: {hemat} km ({str(round(hemat / totals[0] * 100, 1)).replace('.', ',')}%)")
            else:
                print("  Urutan input Anda sudah optimum.")
            if totals[1] > totals[2]:
                print(f"  Catatan: 'kota terdekat berikutnya' ternyata {totals[1] - totals[2]} km lebih panjang dari optimum,")
                print("           artinya cara serakah belum tentu menghasilkan rute terbaik.")
            else:
                print("  Catatan: pada data ini 'kota terdekat berikutnya' kebetulan sama dengan optimum.")

            rute_terakhir = []
            for i in range(len(seq_opt)):
                rute_terakhir.append(seq_opt[i])
            print()
            print("  Rute optimum disimpan untuk menu 9 (jadwal dan biaya).")
            riwayat.append([len(riwayat) + 1, "Optimasi multi-stop", f"{m} tujuan, optimum {totals[2]} km (input {totals[0]} km)"])
        else:
            print("  Dibatalkan.")

    elif pilih == 11:
        print()
        print("  JALUR TERPENDEK DAN SIMULASI JALAN TERTUTUP")
        print("  1. Jalur terpendek antar dua kota (boleh transit)")
        print("  2. Simulasi satu ruas jalan tertutup")
        sub = 0
        while sub == 0:
            teks = input("  Pilih (0 = batal): ").strip()
            if teks == "0":
                sub = -1
            elif teks == "1" or teks == "2":
                sub = int(teks)
            else:
                print("  ! Pilih 1 atau 2.")

        if sub > 0:
            for i in range(n):
                print(f"   {i + 1}. {kota[i]}")
            batal = False
            pasangan = [[], []]
            tanya = ["Ruas yang ditutup (dua nomor kota, contoh 3 5)",
                     "Perjalanan yang dicek (asal dan tujuan, contoh 1 4)"]
            mulai = 0
            if sub == 1:
                mulai = 1
            for q in range(mulai, 2):
                while len(pasangan[q]) == 0 and not batal:
                    mentah = input(f"  {tanya[q]}, 0 = batal: ").strip()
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
                        pasangan[q] = [int(bag[0]) - 1, int(bag[1]) - 1]
                    if pesan != "":
                        print("  ! " + pesan)

            if not batal:
                asal = pasangan[1][0]
                tujuan = pasangan[1][1]
                banyak = 1
                if sub == 2:
                    banyak = 2
                    ta = pasangan[0][0]
                    tb = pasangan[0][1]

                hasil_d = []
                hasil_nxt = []
                for sk in range(banyak):
                    d = []
                    nxt = []
                    for i in range(n):
                        baris_d = []
                        baris_n = []
                        for j in range(n):
                            baris_d.append(jarak[i][j])
                            baris_n.append(j)
                        d.append(baris_d)
                        nxt.append(baris_n)
                    if sk == 1:
                        d[ta][tb] = INF
                        d[tb][ta] = INF
                    for k in range(n):
                        for i in range(n):
                            for j in range(n):
                                if d[i][k] + d[k][j] < d[i][j]:
                                    d[i][j] = d[i][k] + d[k][j]
                                    nxt[i][j] = nxt[i][k]
                    hasil_d.append(d)
                    hasil_nxt.append(nxt)

                teks_jalur = []
                for sk in range(banyak):
                    if hasil_d[sk][asal][tujuan] >= INF:
                        teks_jalur.append("tidak ada jalur (jaringan terputus)")
                    else:
                        u = asal
                        teks = kota[asal]
                        langkah = 0
                        while u != tujuan and langkah <= n:
                            u = hasil_nxt[sk][u][tujuan]
                            teks += " → " + kota[u]
                            langkah += 1
                        teks_jalur.append(teks)

                print()
                langsung = jarak[asal][tujuan]
                print(f"  Perjalanan {kota[asal]} → {kota[tujuan]}")
                print("  " + "─" * 60)
                print(f"  Jarak langsung di matriks : {langsung} km")
                print(f"  Jalur terpendek normal    : {hasil_d[0][asal][tujuan]} km")
                print(f"    {teks_jalur[0]}")
                if hasil_d[0][asal][tujuan] < langsung:
                    print(f"    (lebih pendek {langsung - hasil_d[0][asal][tujuan]} km daripada jarak langsung di matriks)")
                if sub == 2:
                    print()
                    print(f"  Skenario: ruas {kota[ta]} - {kota[tb]} DITUTUP")
                    if hasil_d[1][asal][tujuan] >= INF:
                        print("  Jalur saat ditutup        : tidak ada jalur")
                    else:
                        tambah = hasil_d[1][asal][tujuan] - hasil_d[0][asal][tujuan]
                        print(f"  Jalur saat ditutup        : {hasil_d[1][asal][tujuan]} km")
                        print(f"    {teks_jalur[1]}")
                        if tambah == 0:
                            print("    Tidak ada tambahan jarak, perjalanan ini tidak terdampak.")
                        else:
                            persen = tambah / hasil_d[0][asal][tujuan] * 100
                            tambah_biaya = tambah / konsumsi * harga_bbm
                            teks_bbm = f"{int(round(tambah_biaya)):,}".replace(",", ".")
                            print(f"    Tambahan {tambah} km ({str(round(persen, 1)).replace('.', ',')}%), tambahan BBM sekitar Rp {teks_bbm}")

                    print()
                    print("  Dampak pada seluruh pasangan kota")
                    print("  " + "─" * 60)
                    jml_terdampak = 0
                    total_tambah = 0
                    for i in range(n):
                        for j in range(i + 1, n):
                            if hasil_d[1][i][j] != hasil_d[0][i][j]:
                                jml_terdampak += 1
                                if hasil_d[1][i][j] >= INF:
                                    print(f"  {kota[i]} - {kota[j]}: {hasil_d[0][i][j]} km -> terputus")
                                else:
                                    total_tambah += hasil_d[1][i][j] - hasil_d[0][i][j]
                                    print(f"  {kota[i]} - {kota[j]}: {hasil_d[0][i][j]} km -> {hasil_d[1][i][j]} km (+{hasil_d[1][i][j] - hasil_d[0][i][j]})")
                    if jml_terdampak == 0:
                        print("  Tidak ada pasangan kota yang terdampak.")
                    else:
                        print(f"  {jml_terdampak} dari {n * (n - 1) // 2} pasangan terdampak, total tambahan {total_tambah} km.")
                    riwayat.append([len(riwayat) + 1, "Jalan tertutup", f"{kota[ta]} - {kota[tb]} ditutup, {jml_terdampak} pasangan terdampak"])
                else:
                    riwayat.append([len(riwayat) + 1, "Jalur terpendek", f"{kota[asal]} → {kota[tujuan]}: {hasil_d[0][asal][tujuan]} km"])
            else:
                print("  Dibatalkan.")
        else:
            print("  Dibatalkan.")

    elif pilih == 12:
        print()
        print("  PENENTU LOKASI HUB GUDANG")
        print("  Hub terbaik = kota dengan total jarak ke semua kota lain paling kecil.")
        print("  Mode berbobot mengalikan jarak dengan permintaan tiap kota (km x ton).")
        mode = 0
        while mode == 0:
            teks = input("  Pilih mode: 1 = tanpa bobot, 2 = berbobot permintaan (0 = batal): ").strip()
            if teks == "0":
                mode = -1
            elif teks == "1" or teks == "2":
                mode = int(teks)
            else:
                print("  ! Pilih 1 atau 2.")

        if mode > 0:
            total_jarak = []
            rata = []
            berbobot = []
            dekat = []
            jauh = []
            for i in range(n):
                s = 0
                sb = 0
                d = -1
                j2 = -1
                for j in range(n):
                    if j != i:
                        s += jarak[i][j]
                        sb += jarak[i][j] * permintaan[j]
                        if d == -1 or jarak[i][j] < jarak[i][d]:
                            d = j
                        if j2 == -1 or jarak[i][j] > jarak[i][j2]:
                            j2 = j
                total_jarak.append(s)
                rata.append(s / (n - 1))
                berbobot.append(sb)
                dekat.append(d)
                jauh.append(j2)

            skor = []
            for i in range(n):
                if mode == 1:
                    skor.append(total_jarak[i])
                else:
                    skor.append(berbobot[i])

            urut = []
            for i in range(n):
                urut.append(i)
            for i in range(n - 1):
                terkecil = i
                for j in range(i + 1, n):
                    if skor[urut[j]] < skor[urut[terkecil]]:
                        terkecil = j
                sementara = urut[i]
                urut[i] = urut[terkecil]
                urut[terkecil] = sementara

            skor_maks = skor[urut[n - 1]]
            print()
            if mode == 1:
                print(f"  {'Peringkat':<11}{'Kota':<{lebar_nama + 2}}{'Total km':>10}{'Rata-rata':>11}")
            else:
                print(f"  {'Peringkat':<11}{'Kota':<{lebar_nama + 2}}{'Total km x ton':>16}{'Total km':>10}")
            print("  " + "─" * (lebar_nama + 2 + 11 + 26 + 30))
            for r in range(n):
                i = urut[r]
                panjang = 1
                if skor_maks > 0:
                    panjang = int(skor[i] / skor_maks * 30)
                if panjang < 1:
                    panjang = 1
                tanda = ""
                if r == 0:
                    tanda = "  ★ HUB"
                if mode == 1:
                    print(f"  {r + 1:<11}{kota[i]:<{lebar_nama + 2}}{total_jarak[i]:>10}{str(round(rata[i], 1)).replace('.', ','):>11}  {'█' * panjang}{tanda}")
                else:
                    teks_bobot = f"{berbobot[i]:,}".replace(",", ".")
                    print(f"  {r + 1:<11}{kota[i]:<{lebar_nama + 2}}{teks_bobot:>16}{total_jarak[i]:>10}  {'█' * panjang}{tanda}")
            print("  " + "─" * (lebar_nama + 2 + 11 + 26 + 30))

            h = urut[0]
            print()
            print(f"  ┌─ KARTU HUB: {kota[h]} " + "─" * 30)
            print(f"  │ Total jarak ke kota lain : {total_jarak[h]} km")
            print(f"  │ Rata-rata jarak          : {str(round(rata[h], 1)).replace('.', ',')} km")
            print(f"  │ Kota terdekat            : {kota[dekat[h]]} ({jarak[h][dekat[h]]} km)")
            print(f"  │ Kota terjauh             : {kota[jauh[h]]} ({jarak[h][jauh[h]]} km)")
            print(f"  │ Permintaan kota hub      : {permintaan[h]} ton/minggu")
            print("  └" + "─" * 45)

            menang1 = 0
            menang2 = 0
            for i in range(n):
                if total_jarak[i] < total_jarak[menang1]:
                    menang1 = i
                if berbobot[i] < berbobot[menang2]:
                    menang2 = i
            if menang1 == menang2:
                print(f"  Kedua mode sama-sama memilih {kota[menang1]}.")
            else:
                print(f"  Tanpa bobot memilih {kota[menang1]}, berbobot memilih {kota[menang2]}: permintaan mengubah keputusan.")
            if mode == 1:
                nama_mode = "tanpa bobot"
            else:
                nama_mode = "berbobot"
            riwayat.append([len(riwayat) + 1, "Hub gudang", f"{nama_mode}: hub {kota[h]}"])
        else:
            print("  Dibatalkan.")

    elif pilih == 13:
        print()
        print("  RENCANA PENGIRIMAN ARMADA DARI HUB")
        for i in range(n):
            print(f"   {i + 1}. {kota[i]:<{lebar_nama + 2}}{permintaan[i]:>5} ton")
        hub = -1
        while hub == -1:
            teks = input("  Kota hub / gudang (nomor, 0 = batal): ").strip()
            if teks == "0":
                hub = -2
            elif teks.isdecimal() and int(teks) >= 1 and int(teks) <= n:
                hub = int(teks) - 1
            else:
                print(f"  ! Pilih nomor 1 sampai {n}.")
        v = -1
        if hub >= 0:
            for i in range(len(armada)):
                print(f"   {i + 1}. {armada[i][0]:<20}{(f'{armada[i][2]:g}').replace('.', ','):>5} ton, {(f'{armada[i][1]:g}').replace('.', ',')} km/liter")
            while v == -1:
                teks = input("  Jenis kendaraan (0 = batal): ").strip()
                if teks == "0":
                    v = -2
                elif teks.isdecimal() and int(teks) >= 1 and int(teks) <= len(armada):
                    v = int(teks) - 1
                else:
                    print(f"  ! Pilih nomor 1 sampai {len(armada)}.")

        if v >= 0:
            kapasitas = armada[v][2]
            penuh = []        
            trip = []         
            muatan = []       
            for i in range(n):
                if i != hub and permintaan[i] > 0:
                    rit = int(permintaan[i] // kapasitas)
                    sisa = round(permintaan[i] - rit * kapasitas, 2)
                    if rit > 0:
                        penuh.append([i, rit])
                    if sisa > EPS:
                        trip.append([i])
                        muatan.append(sisa)

            saving = []       
            for x in range(len(trip)):
                for y in range(x + 1, len(trip)):
                    a = trip[x][0]
                    b = trip[y][0]
                    nilai = jarak[hub][a] + jarak[hub][b] - jarak[a][b]
                    if nilai > 0:
                        saving.append([nilai, a, b])

            for i in range(len(saving) - 1):
                for j in range(len(saving) - 1 - i):
                    if saving[j][0] < saving[j + 1][0]:
                        sementara = saving[j]
                        saving[j] = saving[j + 1]
                        saving[j + 1] = sementara

            for sv in saving:
                a = sv[1]
                b = sv[2]
                ta = -1
                tb = -1
                for t in range(len(trip)):
                    if a in trip[t]:
                        ta = t
                    if b in trip[t]:
                        tb = t
                if ta != tb and muatan[ta] + muatan[tb] <= kapasitas + EPS:
                    ujung_a = trip[ta][0] == a or trip[ta][len(trip[ta]) - 1] == a
                    ujung_b = trip[tb][0] == b or trip[tb][len(trip[tb]) - 1] == b
                    if ujung_a and ujung_b:
                        kiri = trip[ta][:]
                        kanan = trip[tb][:]
                        if kiri[len(kiri) - 1] != a:
                            kiri.reverse()
                        if kanan[0] != b:
                            kanan.reverse()
                        trip[ta] = kiri + kanan
                        muatan[ta] = round(muatan[ta] + muatan[tb], 2)
                        trip.pop(tb)
                        muatan.pop(tb)

            total_km = 0
            total_rit = 0
            print()
            print(f"  Hub: {kota[hub]}   Kendaraan: {armada[v][0]} ({str(kapasitas).replace('.', ',')} ton)")
            print("  " + "─" * 70)
            for p in penuh:
                i = p[0]
                km = 2 * jarak[hub][i] * p[1]
                total_km += km
                total_rit += p[1]
                print(f"  Muatan penuh : {kota[hub]} ⇄ {kota[i]}, {p[1]} rit x {str(kapasitas).replace('.', ',')} ton = {km} km")
            for t in range(len(trip)):
                km = 0
                posisi = hub
                teks = kota[hub]
                for c in trip[t]:
                    km += jarak[posisi][c]
                    teks += " → " + kota[c]
                    posisi = c
                km += jarak[posisi][hub]
                teks += " → " + kota[hub]
                total_km += km
                total_rit += 1
                persen = int(round(muatan[t] / kapasitas * 100))
                print(f"  Trip gabungan {t + 1}: {teks}")
                print(f"                 muatan {str(muatan[t]).replace('.', ',')} ton ({persen}%), {km} km")
            print("  " + "─" * 70)
            if total_rit == 0:
                print("  Tidak ada permintaan di luar kota hub.")
            else:
                biaya = total_km / armada[v][1] * harga_bbm
                print(f"  Total rit      : {total_rit} per minggu")
                print(f"  Total jarak    : {total_km} km (pulang-pergi)")
                print(f"  Total biaya BBM: Rp {int(round(biaya)):,}".replace(",", "."))
                print("  Catatan: rit bisa dibagi ke beberapa unit truk atau hari.")
                riwayat.append([len(riwayat) + 1, "Rencana armada", f"hub {kota[hub]}, {total_rit} rit, {total_km} km"])
        else:
            print("  Dibatalkan.")

    elif pilih == 14:
        dalam_sub = True
        while dalam_sub:
            print()
            print("  PENGATURAN (nilai awal adalah asumsi, sesuaikan dengan kasus Anda)")
            print("  " + "─" * 62)
            for i in range(len(param)):
                if i == 1 or i == 6:
                    teks_nilai = f"{param[i]:,}".replace(",", ".")
                else:
                    teks_nilai = f"{param[i]:g}"
                print(f"  {i + 1}. {param_nama[i]:<32}{teks_nilai:>10}  {param_satuan[i]}")
            print(f"  8. Ubah permintaan tiap kota (ton/minggu)")
            print("  0. Kembali ke menu utama")
            teks = input("  Pilih (0-8): ").strip()
            if not teks.isdecimal() or int(teks) > 8:
                print("  ! Pilih angka 0 sampai 8.")
            elif int(teks) == 0:
                dalam_sub = False
            elif int(teks) <= 7:
                idx = int(teks) - 1
                while True:
                    masuk = input(f"  {param_nama[idx]} baru ({param_satuan[idx]}, antara {param_min[idx]:g} dan {param_maks[idx]:g}, x = batal): ").strip().replace(",", ".")
                    if masuk.lower() == "x":
                        print("  Dibatalkan.")
                        break
                    if masuk.replace(".", "", 1).isdecimal() and float(masuk) >= param_min[idx] and float(masuk) <= param_maks[idx]:
                        if idx == 1 or idx == 6:
                            param[idx] = int(float(masuk))
                        else:
                            param[idx] = float(masuk)
                        konsumsi = param[0]
                        harga_bbm = param[1]
                        kecepatan = param[2]
                        batas_jam = param[3]
                        interval = param[4]
                        lama_ist = param[5]
                        tarif_sopir = param[6]
                        print(f"  Berhasil: {param_nama[idx]} sekarang {param[idx]:g} {param_satuan[idx]}.")
                        riwayat.append([len(riwayat) + 1, "Pengaturan", f"{param_nama[idx]} = {param[idx]:g} {param_satuan[idx]}"])
                        break
                    print(f"  ! Masukkan angka antara {param_min[idx]:g} dan {param_maks[idx]:g}.")
            else:
                baru = []
                batal = False
                for i in range(n):
                    if not batal:
                        while True:
                            masuk = input(f"  Permintaan {kota[i]} (sekarang {permintaan[i]}, Enter = tetap, x = batal): ").strip()
                            if masuk == "":
                                baru.append(permintaan[i])
                                break
                            if masuk.lower() == "x":
                                batal = True
                                break
                            if masuk.isdecimal():
                                baru.append(int(masuk))
                                break
                            print("  ! Masukkan bilangan bulat tidak negatif.")
                if batal:
                    print("  Dibatalkan, permintaan tidak berubah.")
                else:
                    jumlah = 0
                    for v in baru:
                        jumlah += v
                    if jumlah == 0:
                        print("  ! Seluruh permintaan nol tidak masuk akal. Perubahan ditolak.")
                    else:
                        for i in range(n):
                            permintaan[i] = baru[i]
                        print("  Permintaan tiap kota berhasil diperbarui.")
                        riwayat.append([len(riwayat) + 1, "Pengaturan", "permintaan tiap kota diperbarui"])

    elif pilih == 15:
        print()
        print("  RIWAYAT AKTIVITAS")
        print("  " + "─" * 70)
        if len(riwayat) == 0:
            print("  Belum ada aktivitas tercatat.")
        else:
            awal = 0
            if len(riwayat) > 15:
                awal = len(riwayat) - 15
                print(f"  (menampilkan 15 aktivitas terakhir dari {len(riwayat)})")
            for i in range(awal, len(riwayat)):
                print(f"  {riwayat[i][0]:>3}. {riwayat[i][1]:<20}{riwayat[i][2]}")
        print("  " + "─" * 70)
        print()
        print("  STATISTIK PENGGUNAAN MENU")
        print("  " + "─" * 70)
        for i in range(1, 16):
            if hitung_menu[i] > 0:
                print(f"  {i:>2}. {menu[i - 1]:<46}{hitung_menu[i]:>3}x  {'█' * hitung_menu[i]}")
        print("  " + "─" * 70)

    if pilih != 0:
        input("\n  Tekan Enter untuk kembali ke menu...")
