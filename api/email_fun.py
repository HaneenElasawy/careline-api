import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def Invitation(sender_name, receiver_email, network_name):
    # Import Python Packages
    #  sender_email = 'nextroute10@gmail.com'
    sender_email = 'blood.donnation.app@gmail.com'
    #  receiver_email = 'am304844@gmail.com'
    cc_email = 'am304844@gmail.com'
    #  password = 'mqqnstqnofxifxgb'# Create Email
    # BloodDonnation222
    # blood.donnation.app@gmail.com
    password = 'ueenqhrcjxzvzemu'

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    msg['Cc'] = cc_email
    msg['Subject'] = 'Blood Donnation'
    message = """"""

    msg.attach(MIMEText(message, 'html'))
    mailserver = smtplib.SMTP('smtp.gmail.com', 587)
# identify ourselves to smtp gmail client
    mailserver.ehlo()
# secure our email with tls encryption
    mailserver.starttls()
# re-identify ourselves as an encrypted connection
    mailserver.ehlo()
    mailserver.login(sender_email, password)

# mailserver.sendmail(sender_email,receiver_email,msg.as_string())
    mailserver.sendmail(msg["From"], msg["To"].split(","), msg.as_string())

    mailserver.quit()
    print('email sent successfully')


Invitation('blood Donation team',
           'ahmed.mahmoud.saleh1998@gmail.com', 'network_name')
# BloodDonnation222
# blood.donnation.app@gmail.com
