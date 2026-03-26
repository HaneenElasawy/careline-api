from django.db import models
from django.utils.timezone import now
from django.core.exceptions import ValidationError

# OPTIONS

BLOOD_OPTIONS = [("A+", "A+"), ("A-", "A-"), ("B+", "B+"), ("B-", "B-"),
                 ("O+", "O+"), ("O-", "O-"), ("AB+", "AB+"), ("AB-", "AB-")]
GENDER_OPTIONS = [("Male", "Male"), ("Female", "Female")]
MARITAL_OPTIONS = [("Single", "Single"), ("Married", "Married")]
REQUEST_STATUS_OPTIONS=[("In-progrees","In-progrees"),('Done','Done'),('User-Cancel','User-Cancel'),('Hospital-Cancel','Hospital-Cancel')]

# Images floder

USER_PHOTO = "users/photos/"
DOCTOR_PHOTO = "hospitals/doctor/images/"
HOSPITAL_PHOTO = "hospitals/images/"
DEPARTMENT_PHOTO = "departments/images/"
PRODUCT_PHOTO = "products/products/"
PRODUCT_CATEGORY_PHOTO = "products/categories/"
CT_SCAN_PHOTO = "ct_scans/images/"

# User Model


class User(models.Model):
    # Personal data
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255,blank=True, null=True)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=255)
    photo = models.ImageField(upload_to=USER_PHOTO, blank=True, null=True)
    gender = models.CharField(max_length=10, choices=GENDER_OPTIONS, blank=True, null=True)
    date_of_birth = models.DateField(blank=True, null=True)
    phone = models.CharField(max_length=15, unique=True, blank=True, null=True)
    location= models.CharField(max_length=255)
    last_login = models.DateTimeField(blank=True, null=True)

    def update_last_login(self):
        self.last_login = now()
        self.save(update_fields=['last_login'])

    # Activation data
    verified = models.BooleanField(default=False, blank=True, null=True)
    verification_code = models.CharField(max_length=10, blank=True, null=True)

    # Medical data
    blood_type = models.CharField(max_length=3, choices=BLOOD_OPTIONS, blank=True, null=True)
    marital_status = models.CharField(max_length=20, choices=MARITAL_OPTIONS, blank=True, null=True)
    number_of_children = models.PositiveIntegerField(default=0, blank=True, null=True)
    education = models.CharField(max_length=255, blank=True, null=True)
    use_of_caffeine = models.BooleanField(default=False, blank=True, null=True)
    smoking = models.BooleanField(default=False, blank=True, null=True)
    alcohol_consumption = models.BooleanField(default=False, blank=True, null=True)
    drug_use = models.BooleanField(default=False, blank=True, null=True)
    diabetic_patient = models.BooleanField(default=False, blank=True, null=True)
    blood_pressure_patient = models.BooleanField(default=False, blank=True, null=True)
    points=models.IntegerField(default=0)


# Hospital Model
class Hospital(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    address = models.TextField()
    region = models.CharField(max_length=255)
    phone = models.CharField(max_length=15, unique=True)
    image = models.ImageField(upload_to=HOSPITAL_PHOTO, blank=True, null=True)
    
    def __str__(self):
        return self.name


# Department Model
class Department(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    arabic_name = models.CharField(max_length=255,blank=True, null=True)
    image = models.ImageField(upload_to=DEPARTMENT_PHOTO, blank=True, null=True)
    
    def __str__(self):
        return self.name


# HospitalDepartment Model
class HospitalDepartment(models.Model):
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)


# Doctor Model
class Doctor(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    description = models.TextField()
    age = models.PositiveIntegerField()
    education_level = models.CharField(max_length=255)
    check_time_from = models.TimeField()
    check_time_to = models.TimeField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    image = models.ImageField(upload_to=DOCTOR_PHOTO, blank=True, null=True)
    department = models.ForeignKey(Department, on_delete=models.CASCADE)
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


# Blood Donation Request Model
class BloodDonorRequest(models.Model):
    id = models.AutoField(primary_key=True)
    quantity = models.FloatField()
    blood_type = models.CharField(max_length=3, choices=BLOOD_OPTIONS)
    date = models.DateField(auto_now_add=True)
    request_status = models.CharField(max_length=50,choices=REQUEST_STATUS_OPTIONS,default='In-progrees')
    donation_date = models.DateField(blank=True, null=True)
    verification_date = models.DateField(blank=True, null=True)
    comment=models.TextField(blank=True,null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)


# Blood Patient Request Model
class BloodPatientRequest(models.Model):
    id = models.AutoField(primary_key=True)
    quantity = models.FloatField()
    blood_type = models.CharField(max_length=3, choices=BLOOD_OPTIONS)
    date = models.DateField(auto_now_add=True)
    request_status = models.CharField(max_length=50,choices=REQUEST_STATUS_OPTIONS,default='In-progrees')
    donation_date = models.DateField(blank=True, null=True)
    verification_date = models.DateField(blank=True, null=True)
    comment=models.TextField(blank=True,null=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)


# Points Model
class Points(models.Model):
    id = models.AutoField(primary_key=True)
    request = models.ForeignKey(BloodPatientRequest, on_delete=models.CASCADE)
    value = models.PositiveIntegerField()


# Product Category Model
class ProductCategory(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    arabic_name = models.CharField(max_length=255, blank=True, null=True)
    image = models.ImageField(upload_to=PRODUCT_CATEGORY_PHOTO, blank=True, null=True)

    def __str__(self):
        return self.name

# Product Model
class Product(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    arabic_name = models.CharField(max_length=255, blank=True, null=True)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2)
    quantity = models.PositiveIntegerField()
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    image = models.ImageField(upload_to=PRODUCT_PHOTO, blank=True, null=True)
    product_category = models.ForeignKey(
        ProductCategory, on_delete=models.CASCADE)

    def __str__(self):
        return self.name
# Product Request Model
class ProductRequest(models.Model):
    id = models.AutoField(primary_key=True)
    date = models.DateField()
    total_price = models.DecimalField(max_digits=10, decimal_places=2)
    points_consumption = models.PositiveIntegerField()
    comment=models.TextField(blank=True,null=True)
    products=models.ManyToManyField('Product',related_name='order_products')
    hospital = models.ForeignKey(Hospital, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def save(self, *args, **kwargs):
        # Check if the user has enough points before saving
        if self.user.points < self.points_consumption:
            raise ValidationError("User doesn't have enough points to complete this order")

        # Call the superclass save method to actually save the instance
        super().save(*args, **kwargs)



# # Product Order Content Model
# class ProductOrderContent(models.Model):
#     request = models.ForeignKey(ProductRequest, on_delete=models.CASCADE)
#     product = models.ForeignKey(Product, on_delete=models.CASCADE)
#     quantity = models.PositiveIntegerField()


# # CT Scan Request Model
# class CtScanRequest(models.Model):
#     id = models.AutoField(primary_key=True)
#     image = models.ImageField(upload_to=CT_SCAN_PHOTO)
#     result = models.TextField()
#     date = models.DateField()
#     user = models.ForeignKey(User, on_delete=models.CASCADE)