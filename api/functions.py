from django.db.models import ImageField, ForeignKey
import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart


def get_filter_fields(model):
    filterset_fields = []
    for field in model._meta.fields:
        if isinstance(field, ImageField):
            continue  # Skip image fields
        elif isinstance(field, ForeignKey):
            # Add all fields of the related model using double underscore notation
            related_fields = [f"{field.name}__{rel_field.name}" for rel_field in field.related_model._meta.fields if not isinstance(
                rel_field, ImageField)]
            filterset_fields.extend(related_fields)
        else:
            filterset_fields.append(field.name)

    return filterset_fields


def Notification(receiver_email,message):
    sender_email = 'blood.donnation.app@gmail.com'
    # cc_email = ''
    # BloodDonnation222
    password = 'ueenqhrcjxzvzemu'

    msg = MIMEMultipart()
    msg['From'] = sender_email
    msg['To'] = receiver_email
    # msg['Cc'] = cc_email
    msg['Subject'] = 'Blood Donnation'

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
