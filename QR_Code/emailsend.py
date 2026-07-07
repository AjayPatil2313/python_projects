import smtplib as sm

ob = sm.SMTP('smtp.gmail.com',587)
ob.ehlo()
ob.starttls()  
ob.login('ajayraje3967@gmail.com','ajay@123')
subject="test python"
body="I love Python"
msg="subject:{}\n\n{}".format(subject,body)
listadd=['ajayraje3167@gmail.com','ajayraje39647@gmail.com']

ob.sendmail('ajayraje3967@gmail.com',listadd,msg)

print("send mail")
ob,quit()
