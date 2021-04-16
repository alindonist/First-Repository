from smtplib import SMTP
# Simple Mail Transfer Protocol
# Basit Mail Transfer Protocolü

# Mail Mesaj Bilgisi

a1 = str(input("Mail Adresinizi Girin\n"))
a2 = str(input("Şifrenizi Girim\n"))
a3 = str(input("Başlığı Girin\n"))
a4 = str(input("Mesajınızı Girin\n"))
a5 = str(input("Gönderilecek Kişinin Mail Adresini Girin\n"))

subject = a3
message = a4
content = "Subject: {0}\n\n{1}".format(subject,message)

# Hesap Bilgileri
myMailAdress = a1
password = a2

# Kime Gönderilecek

sendTo = a5
mail = SMTP("smtp.gmail.com",587)
mail.ehlo()# mail sunucusuna bağlanmak için
mail.starttls()# maili şifreli bir şekilde göndermek için
mail.login(myMailAdress,password)# hesaba giriş yapmak için
mail.sendmail(myMailAdress, sendTo,content.encode("utf-8"))
print("Mail gönderme işlemi tamamlandı")
