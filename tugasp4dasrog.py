print("===============================================")
Nkar = input('Nama Karyawan : ')
gol = int(input('Golongan Jabatan (1/2/3) : '))
Pendik = input('Pendidikan (SMA/D1/D3/S1): ')
jjk = int(input('Jumlah Jam Kerja : '))
gpokok = 300000
print("===============================================")


if gol == 1:
    pjabatan = 0.05
    if Pendik == 'SMA':
        persentase = 0.025
    elif Pendik == 'D1':
        persentase = 0.05
    elif Pendik == 'D3':
        persentase = 0.2
    elif Pendik == 'S1':
        persentase = 0.3
    else:
        persentase = 0

elif gol == 2:
    pjabatan = 0.1
    if Pendik == 'SMA':
        persentase = 0.025
    elif Pendik == 'D1':
        persentase = 0.05
    elif Pendik == 'D3':
        persentase = 0.2
    elif Pendik == 'S1':
        persentase = 0.3
    else:
        persentase = 0

elif gol == 3:
    pjabatan = 0.15
    if Pendik == 'SMA':
        persentase = 0.025
    elif Pendik == 'D1':
        persentase = 0.05
    elif Pendik == 'D3':
        persentase = 0.2
    elif Pendik == 'S1':
        persentase = 0.3
    else:
        persentase = 0
else:
    print('golongan tidak ditemukan')

if jjk > 8:
    honor = (jjk - 8) * 3500
else:
    honor = 0

#OUTPUT

tj = gpokok * pjabatan
tp = gpokok * persentase
totgaji = gpokok + tj + tp + honor

print("\n===============================================")
print("Nama Karyawan         :", Nkar)
print("Tunjangan Jabatan     : Rp.", int(tj))
print("Tunjangan Pendidikan  : Rp.", int(tp))
print("Honor Lembur          : Rp.", int(honor))
print("-----------------------------------------------")
print("Total Gaji            : Rp.", int(totgaji))
print("===============================================")