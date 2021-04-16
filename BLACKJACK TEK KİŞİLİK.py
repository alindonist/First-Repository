
import random
kartlar = [1,1,2,3,4,5,6,7,8,9]
puan=int(0)
print("Blackjack Oyununa Hoşgeldiniz")
def kart_iste():
    global puan
    a1 = random.choice(kartlar)
    if int(a1) == int(1):
        a2 = input("As kartı aldınız 11 olarak mı oynayacaksınız 1 olarak mı ?\n")
        if int(a2) == int(11):
            puan+=11
            devam()
        elif int(a2) == int(1):
            puan+=1
            devam()
    else:
        puan+=int(a1)
        devam()
def devam():
    global puan
    if int(puan) == int(21):
        print("Kazandın !!!")
        a45 = input(" ")
    elif int(puan) > int(21):
        print("Kaybettin Puanın {}".format(puan))
        analog_interface()
    else:
        a1 = input("Puanınız {} Kağıt İstiyormusunuz ? (1/2) (1 Kart Al) (2 Kart Alma) \n".format(puan))
        if int(a1) == int(1):
            kart_iste()
        elif int(a1) == int(2):
            print("Puanınız {}".format(puan))
            analog_interface()

def analog_interface():
    a4 = input("""
            [1] Tek Kişilik Oyna




\n""")
    if int(a4) == int(1):
        devam()
analog_interface()
