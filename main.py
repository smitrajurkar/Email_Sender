#main function
import singleEmailsend
import   bulkEmailsend

if __name__=="__main__":
    subject=input("Enter subject: ")
    body=input("Enter body: ")
    choice = int(input("Select your operation \n Select 1 for single email \n select 2 for bulk email: "))
    if choice==1:
        email=input("Please enter reciver email adress: ").strip()
        singleEmailsend.single_email_send(
        to_email=email,
        subject=subject,
        body=body
    )
    elif choice==2:
        emails=input("Enter email adresses sperated by comma: ").strip().split(",")
        bulkEmailsend.bulk_email_send(
        email=emails,
        subject=subject,
        body=body
        )