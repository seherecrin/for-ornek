# Soru: Sınıf yoklaması ve en yüksek not

# Kullanıcıdan 4 öğrencinin notunu tek tek al.

# Notların toplamı
# En yüksek not
# 50 ve üstü alan öğrenci sayısı (kaç kişi geçti)
toplam = 0
en_yuksek = 0
gecen = 0

for i in range(4):
    x = float(input(f"{i+1}. öğrencinin notu: "))
    toplam += x
    if x > en_yuksek:
        en_yuksek = x
    if x >= 50:
        gecen += 1

print("Toplam:", toplam)
print("En yüksek not:", en_yuksek)
print("Geçen öğrenci sayısı:", gecen)
























