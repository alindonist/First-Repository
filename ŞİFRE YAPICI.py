import random
import time
def şifre_yapıcı():
    karakterler = ["a","b","c","d","e","f","g","h","i","j","k","l","m","n","o","p","r","s","t","u","v","y","z","1","2","3","4","5","6","7","8","9","0","A","B","C","D","E","F","G","H","İ","J","K","L","M","N","O","Ö","P","R","S","T","U","V","Y","Z",]
    a1 = int(input("Kaç Karakterli Bir Şifre Oluşturmak İstiyorsunuz ?\n"))
    for i in range(a1):
        dosya = open("şifreler.txt","a")
        dosya.write(random.choice(karakterler))
        dosya.close()

    a3 = str(input("Şifre Neyin Şifresi ?\n"))
    dosya = open("şifreler.txt","a")
    dosya.write(" = ")
    dosya.write(a3+"\n")
    dosya.close()
    dosya = open("şifreler.txt","r")
    satırlar = dosya.readlines()
    dosya.close()
    print(satırlar)
    time.sleep(5)
try:
    şifre_yapıcı()
except:
    print("Hata !!!")
try:
    a2 = input("Başka Şifre Oluşturmak İstiyor musunuz ? (Y/N)\n")
except:
    print("Hata !!!")
if a2.lower == "y":
    try:
        şifre_yapıcı()
    except:
        print("Hata !!!")
else:
    print("Tamamlandı !")
