def hesap_makinesi():
    print("Hesap Makinesi")
    print("1-Toplama")
    print("2-Çıkarma")
    print("3-Çarpma")
    print("4-Bölme")

    sec = input("Seçiminizi yapın (1-2-3-4): ")
    sayi1 = float(input("Birinci sayıyı girin: "))
    sayi2 = float(input("İkinci sayıyı girin: "))

    if sec == "1":
        print("Sonuç:", sayi1 + sayi2)
    elif sec == "2":
        print("Sonuç:", sayi1 - sayi2)
    elif sec == "3":
        print("Sonuç:", sayi1 * sayi2)
    elif sec == "4":
        if sayi2 != 0:
            print("Sonuç:", sayi1 / sayi2)
        else:
            print("Bir sayı 0'a bölünemez!")
    else:
        print("Geçersiz seçim!")


hesap_makinesi()
