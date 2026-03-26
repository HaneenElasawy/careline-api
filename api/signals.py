
# code
from django.db.models.signals import post_save, pre_save
from django.dispatch import receiver
from .models import BloodDonorRequest, Points, ProductRequest, User, BloodPatientRequest
from .functions import Notification
from .message import donation_request_email ,donation_patient_request_email, signup_email as signup_email_msg ,request_done_email,request_canceld_hospital_email,request_canceld_user_email,response_done_take_blood_request

 
 
@receiver(post_save, sender=BloodDonorRequest)  
def send_blood_donor_request_email(sender, instance, created, **kwargs):
    if created:
        Notification(instance.user.email,donation_request_email.format(appointment_date=instance.date,request_date=instance.donation_date,blood_type=instance.blood_type,hospital=instance.hospital.name))
    else :
        if instance.request_status=='Done':
            user=User.objects.filter(email=instance.user.email)[0]
            user.points +=10
            user.save()
            Notification(instance.user.email,request_done_email.format(appointment_date=instance.date,request_date=instance.donation_date,blood_type=instance.blood_type,hospital=instance.hospital.name))

        elif instance.request_status=='Hospital-Cancel':
                Notification(instance.user.email,request_canceld_hospital_email.format(appointment_date=instance.date,request_date=instance.donation_date,blood_type=instance.blood_type,hospital=instance.hospital.name))

        elif instance.request_status=='User-Cancel':
                Notification(instance.user.email,request_canceld_user_email.format(appointment_date=instance.date,request_date=instance.donation_date,blood_type=instance.blood_type,hospital=instance.hospital.name))
            
@receiver(post_save, sender=BloodPatientRequest)
def send_blood_patient_request_email(sender, instance, created, **kwargs):
    if created:
        Notification(instance.user.email,donation_patient_request_email.format(appointment_date=instance.date,request_date=instance.donation_date,blood_type=instance.blood_type,hospital=instance.hospital.name))


    else :
        if instance.request_status=='Done':
            Notification(instance.user.email,response_done_take_blood_request.format(appointment_date=instance.date,request_date=instance.donation_date,blood_type=instance.blood_type,hospital=instance.hospital.name))

        elif instance.request_status=='Hospital-Cancel':
                Notification(instance.user.email,request_canceld_hospital_email.format(appointment_date=instance.date,request_date=instance.donation_date,blood_type=instance.blood_type,hospital=instance.hospital.name))

        elif instance.request_status=='User-Cancel':
                Notification(instance.user.email,request_canceld_user_email.format(appointment_date=instance.date,request_date=instance.donation_date,blood_type=instance.blood_type,hospital=instance.hospital.name))


@receiver(post_save, sender=User) 
def signup_email(sender, instance, created, **kwargs):
    if created:
        Notification(instance.email,signup_email_msg.format(
    name=instance.name,
    email=instance.email,
    blood_type=instance.blood_type,
    location=instance.location,
)
)



# @receiver(pre_save, sender=ProductRequest)  
# def order_request(sender, instance, **kwargs):
#     if not instance.pk or instance.pk :
#         user = instance.user
#         if user.points < instance.points_consumption:
#             raise Exception("User doesn't have enough points to complete this order")

@receiver(post_save, sender=ProductRequest)  
def request_points_consumption(sender, instance, created, **kwargs):
    
    if created and instance.points_consumption:
        user= instance.user
        user.points = user.points-instance.points_consumption
        user.save()
