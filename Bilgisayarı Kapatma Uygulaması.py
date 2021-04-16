import os ,tkinter,sys
from tkinter import *
from tkinter import messagebox
saniye = int(input("Saniyeyi Girin\n"))
dakika = int(input("Dakika Girin\n"))
saat = int(input("Saat Girin\n"))


def kapat(saniye,dakika,saat):
    topla = (saat*3600) + (dakika*60) + saniye
    os.system("shutdown -s -t %s"%topla)# windows kapatma komutu
    print("Bilgisayar "+str(saat)+" saat "+str(dakika)+" dakika "+str(saniye)+" saniye sonra kapanacak")
try:
    kapat(saniye,dakika,saat)
except:
    print("Bir Hatayla Karşılaştık !!!")
def iptal():
    os.system("shutdown -a")# windows kapatmayı iptal etme
    print("Kapatma İptal Edildi !!!")

soru = int(input("Bilgisayarın Kapanmasını İptal Etmek İçin 1'e Tıklayın\n"))

if soru == 1:
    try:
        iptal()
    except:
        print("Bir Hatayla Karşılaştık !!!")
        os.system("shutdown -a")
        print("Kapatma Otomatik İptal Edildi")
# Misson Passed Respect +99
