

class Email_Notification():
    def send(self):
        print("sending email to  customer...")

class SMS_Notification():
    def  send(self):
        print("sending sms to  customer...")

class Instagram_Notification():

    def send(self):
        print("sending messageto  customer via instagram")


obj_email = Email_Notification()
obj_sms = SMS_Notification()
obj_insta = Instagram_Notification()


for msg_type in (obj_email,obj_sms,obj_insta):
    msg_type.send()


    
