while True:
    import random
    try:
        seçenekler = ["TAŞ","KAĞIT","MAKAS"]
        a1 = int(input("Kaç El Oynamak İstiyorsunuz ?\n"))
        if a1 == 2006:
                print("Hoşgeldin Admin")
        else:
            for i in range(a1):
                a2=random.choice(seçenekler)
                a3 = input("Tercihinizi Girin\n")
                print(a2)
                if str(a2) == str(a3.upper()):
                    print("Berabere Kaldık La :D")
                elif str(a3.upper()) == "TAŞ" and a2 == "KAĞIT":
                    print("Bu Eli Ben Kazandım :D")
                elif str(a3.upper()) == "TAŞ" and a2 == "MAKAS":
                    print("Bu Eli Sen Kazandın")
                elif str(a3.upper()) == "MAKAS" and a2 == "KAĞIT":
                    print("Bu Eli Sen Kazandın")
                elif str(a3.upper()) == "MAKAS" and a2 == "TAŞ":
                    print("Bu Eli Ben Kazandım :D")
                elif str(a3.upper()) == "KAĞIT" and a2 == "TAŞ":
                    print("Bu Eli Sen Kazandın")
                elif str(a3.upper()) == "KAĞIT" and a2 == "MAKAS":
                    print("Bu Eli Ben Kazandım :D")
        
    except:
        print("Bir Hata İle Karşılaştık Sadece Ekrana Kağıt, Taş veya Makas Yazın\nKaç El Oynamak İstiyorsunuz Bölümüne İse Sadece Kaç El Oynamak İstediğinizi Sayılar İle Yazın")
        
