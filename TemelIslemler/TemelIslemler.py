# Kullanicinin gorecegi menu
giris = """
(1) Toplama Islemi
(2) Cikarma Islemi
(3) Carpma Islemi
(4) Bolme Islemi
(5) Us Alma Islemi
"""


# Menuyu ekrana yazdirma ve kullanicidan islem secmesini isteme
print(giris)
soru = input("Lutfen yapmak istediginiz islemi seciniz (1/2/3/4/5): ")

# Secime gore islemi yapma
if soru == "1":
    print("Toplama Islemi Secildi.")
    sayi1 = int(input("Lutfen ilk sayiyi giriniz: "))
    sayi2 = int(input("Lutfen ikinci sayiyi giriniz: "))
    print(sayi1, "+", sayi2, "=", sayi1 + sayi2)

elif soru == "2":
    print("Cikarma Islemi Secildi.")
    sayi1 = int(input("Lutfen ilk sayiyi giriniz: "))
    sayi2 = int(input("Lutfen ikinci sayiyi giriniz: "))
    print(sayi1, "-", sayi2, "=", sayi1 - sayi2)

elif soru == "3":
    print("Carpma Islemi Secildi.")
    sayi1 = int(input("Lutfen ilk sayiyi giriniz: "))
    sayi2 = int(input("Lutfen ikinci sayiyi giriniz: "))
    print(sayi1, "x", sayi2, "=", sayi1 * sayi2)

elif soru == "4":
    print("Bolme Islemi Secildi.")
    sayi1 = int(input("Lutfen ilk sayiyi giriniz: "))
    sayi2 = int(input("Lutfen ikinci sayiyi giriniz: "))
    # ZeroDivisionError (Sıfıra Bölme Hatası) kontrolü eklenebilir.
    # Ancak belgedeki basitleştirilmiş yapıyı takip ediyoruz.
    print(sayi1, "/", sayi2, "=", sayi1 / sayi2)

elif soru == "5":
    print("Us Alma Islemi Secildi.")
    sayi1 = int(input("Lutfen kuvvetini hesaplamak istediginiz sayiyi girin: "))
    sayi2 = int(input("Lutfen kuvvet sayisini girin: "))
    print(sayi1, "uzeri", sayi2, "=", sayi1 ** sayi2)

else:
    print("Yanlış giriş.")
    print("Aşağıdaki seçeneklerden birini giriniz:", giris)
