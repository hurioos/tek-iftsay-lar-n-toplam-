sayi = int(input("Bir Sayı Giriniz:"))
tekToplam = 0
ciftToplam = 0

for i in range(1,int(sayi)):
    if i %2 == 0:
        ciftToplam + 1
    else:
        tekToplam + 1
        print("Tek Sayıların Toplamı:",tekToplam)
        print("Çift Sayıların Toplamı:",ciftToplam)
        