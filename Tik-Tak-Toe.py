import random
A1 = ["-"]
A2 = ["-"]
A3 = ["-"]
B1 = ["-"]
B2 = ["-"]
B3 = ["-"]
C1 = ["-"]
C2 = ["-"]
C3 = ["-"]
seçenekler = [list(A1),list(A2),list(A3),list(B1),list(B2),list(B3),list(C1),list(C2),list(C3)]

def sonraki_el():
    global A1,A2,A3,B1,B2,B3,C1,C2,C3,seçenekler
    A1.pop()
    A1.append("-")
    A2.pop()
    A2.append("-")
    A3.pop()
    A3.append("-")
    B1.pop()
    B1.append("-")
    B2.pop()
    B2.append("-")
    B3.pop()
    B3.append("-")
    C1.pop()
    C1.append("-")
    C2.pop()
    C2.append("-")
    C3.pop()
    C3.append("-")
    seçenekler = [list(A1),list(A2),list(A3),list(B1),list(B2),list(B3),list(C1),list(C2),list(C3)]
    try:
        Başlangıç()
    except:
        print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
        sonraki_el()

def Başlangıç():
    a2 = input("""

        [1] Nasıl Oynanır
        [2] Oyuna Başla


""")

    if int(a2) == 1:
        print("Oyun başladığında ilk sıra sizde olur hangi kutucuğu doldurmak istiyorsanız kutunun sırasındaki harfi ve kendi satırında kaçıncı kutu olduğunu boşluk karakterini kullanmadan yazmanız gerekir örneğin ilk kutucuğu seçmek istiyorum derseniz A1 demeniz gerekir. İyi oyunlar :)")
        print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
        try:
            Başlangıç()
        except:
            print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
            sonraki_el()
    elif int(a2) == 2:
        try:
            Oyuncunun_Sırası()
        except:
            print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
            sonraki_el()

def Bilgisayarın_Sırası():
    global A1,A2,A3,B1,B2,B3,C1,C2,C3,seçenekler
    if "O" in A1 and "O" in A2 and "O" in A3 or "O" in A1 and "O" in B1 and "O" in C1 or "O" in A1 and "O" in B2 and "O" in C3 or "O" in A2 and "O" in B2 and "O" in C2 or "O" in A3 and "O" in B3 and "O" in C3 or A3 and "O" in B2 and "O" in C1 or "O" in B1 and "O" in B2 and "O" in B3 or "O" in C1 and "O" in C2 and "O" in C3:
        print("Bilgisayar Kazandı !!!")
        try:
            sonraki_el()
        except:
            print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
            sonraki_el()
    elif "X" in A1 and "X" in A2 and "X" in A3 or "X" in A1 and "X" in B1 and "X" in C1 or "X" in A1 and "X" in B2 and "X" in C3 or "X" in A2 and "X" in B2 and "X" in C2 or "X" in A3 and "X" in B3 and "X" in C3 or A3 and "X" in B2 and "X" in C1 or "X" in B1 and "X" in B2 and "X" in B3 or "X" in C1 and "X" in C2 and "X" in C3 :
        print("Sen Kazandın !!!")
        try:
            sonraki_el()
        except:
            print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
            sonraki_el()
    else:
        a3 = random.choice(seçenekler)
        if str(a3) == A1:
            A1.pop()
            A1.append("O")
            del seçenekler[0]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayar Sırasını Oynadı Sıra Sende")
            try:
                Oyuncunun_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return A1,seçenekler
        elif str(a3) == str(A2):
            a4 = seçenekler.index(A2)
            A2.pop()
            A2.append("O")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayar Sırasını Oynadı Sıra Sende")
            try:
                Oyuncunun_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return A2,seçenekler
        elif str(a3) == str(A3):
            a4 = seçenekler.index(A3)
            A3.pop()
            A3.append("O")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayar Sırasını Oynadı Sıra Sende")
            try:
                Oyuncunun_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return A3,seçenekler
        elif str(a3) == str(B1):
            a4 = seçenekler.index(B1)
            B1.pop()
            B1.append("O")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayar Sırasını Oynadı Sıra Sende")
            try:
                Oyuncunun_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return B2,seçenekler
        elif str(a3) == str(B2):
            a4 = seçenekler.index(B2)
            B2.pop()
            B2.append("O")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayar Sırasını Oynadı Sıra Sende")
            try:
                Oyuncunun_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return B2,seçenekler
        elif str(a3) == str(B3):
            a4 = seçenekler.index(B3)
            B3.pop()
            B3.append("O")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayar Sırasını Oynadı Sıra Sende")
            try:
                Oyuncunun_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return B3,seçenekler
        elif str(a3) == str(C1):
            a4 = seçenekler.index(C1)
            C1.pop()
            C1.append("O")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayar Sırasını Oynadı Sıra Sende")
            try:
                Oyuncunun_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return C1,seçenekler
        elif str(a3) == str(C2):
            a4 = seçenekler.index(C2)
            C2.pop()
            C2.append("O")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayar Sırasını Oynadı Sıra Sende")
            try:
                Oyuncunun_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return C2,seçenekler
        elif str(a3) == str(C3):
            a4 = seçenekler.index(C3)
            C3.pop()
            C3.append("O")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayar Sırasını Oynadı Sıra Sende")
            try:
                Oyuncunun_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return C3,seçenekler

def Oyuncunun_Sırası():
    global A1,A2,A3,B1,B2,B3,C1,C2,C3
    if "X" in A1 and "X" in A2 and "X" in A3 or "X" in A1 and "X" in B1 and "X" in C1 or "X" in A1 and "X" in B2 and "X" in C3 or "X" in A2 and "X" in B2 and "X" in C2 or "X" in A3 and "X" in B3 and "X" in C3 or A3 and "X" in B2 and "X" in C1 or "X" in B1 and "X" in B2 and "X" in B3 or "X" in C1 and "X" in C2 and "X" in C3 :
        print("Sen Kazandın !!!")
        try:
            sonraki_el()
        except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                Başlangıç()
    elif "O" in A1 and "O" in A2 and "O" in A3 or "O" in A1 and "O" in B1 and "O" in C1 or "O" in A1 and "O" in B2 and "O" in C3 or "O" in A2 and "O" in B2 and "O" in C2 or "O" in A3 and "O" in B3 and "O" in C3 or A3 and "O" in B2 and "O" in C1 or "O" in B1 and "O" in B2 and "O" in B3 or "O" in C1 and "O" in C2 and "O" in C3:
        print("Bilgisayar Kazandı !!!")
        try:
            sonraki_el()
        except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
    else:
        print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
        print("Sizin Sıranız")
        a1 = input("Seçmek İstediğiniz Kutucuğu Oyunun Kurallarına Göre Yazın\n")
        a2 = a1.upper()
        if str(a2) == str("A1"):
            A1.pop()
            A1.append("X")
            del seçenekler[0]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayarın Sırası...")
            try:
                Bilgisayarın_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return A1,seçenekler
        elif str(a2) == str("A2"):
            a4 = seçenekler.index(A2)
            A2.pop()
            A2.append("X")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayarın Sırası...")
            try:
                Bilgisayarın_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return A2,seçenekler
        elif str(a2) == str("A3"):
            a4 = seçenekler.index(A3)
            A3.pop()
            A3.append("X")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayarın Sırası...")
            try:
                Bilgisayarın_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return A3,seçenekler
        elif str(a2) == str("B1"):
            a4 = seçenekler.index(B1)
            B1.pop()
            B1.append("X")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayarın Sırası...")
            try:
                Bilgisayarın_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return B1,seçenekler
        elif str(a2) == str("B2"):
            a4 = seçenekler.index(B2)
            B2.pop()
            B2.append("X")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayarın Sırası...")
            try:
                Bilgisayarın_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return B2,seçenekler
        elif str(a2) == str("B3"):
            a4 = seçenekler.index(B3)
            B3.pop()
            B3.append("X")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayarın Sırası...")
            try:
                Bilgisayarın_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return B3,seçenekler
        elif str(a2) == str("C1"):
            a4 = seçenekler.index(C1)
            C1.pop()
            C1.append("X")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayarın Sırası...")
            try:
                Bilgisayarın_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return C1,seçenekler
        elif str(a2) == str("C2"):
            a4 = seçenekler.index(C2)
            C2.pop()
            C2.append("X")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayarın Sırası...")
            try:
                Bilgisayarın_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return C2,seçenekler
        elif str(a2) == str("C3"):
            a4 = seçenekler.index(C3)
            C3.pop()
            C3.append("X")
            del seçenekler[a4]
            print("","A",list(A1),list(A2),list(A3),"\n","B",list(B1),list(B2),list(B3),"\n","C",list(C1),list(C2),list(C3),"\n")
            print("Bilgisayarın Sırası...")
            try:
                Bilgisayarın_Sırası()
            except:
                print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
                sonraki_el()
            return C3,seçenekler
        else:
            print("Bir Hatayla Karşılaştık Oyunun Kurallarını Görmek İçin 2'ye Basın")
            sonraki_el()
            



        
    





Başlangıç()
