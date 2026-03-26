from django.contrib import admin
from import_export.admin import ImportExportModelAdmin
from import_export import resources
from .models import (
    User, Hospital, Department, HospitalDepartment, Doctor,
    ProductCategory, Product, BloodDonorRequest, BloodPatientRequest,
    Points, ProductRequest
)

# Resource classes for import-export
class UserResource(resources.ModelResource):
    class Meta:
        model = User

class HospitalResource(resources.ModelResource):
    class Meta:
        model = Hospital

class DepartmentResource(resources.ModelResource):
    class Meta:
        model = Department

class HospitalDepartmentResource(resources.ModelResource):
    class Meta:
        model = HospitalDepartment

class DoctorResource(resources.ModelResource):
    class Meta:
        model = Doctor

class ProductCategoryResource(resources.ModelResource):
    class Meta:
        model = ProductCategory

class ProductResource(resources.ModelResource):
    class Meta:
        model = Product

class BloodDonorRequestResource(resources.ModelResource):
    class Meta:
        model = BloodDonorRequest

class BloodPatientRequestResource(resources.ModelResource):
    class Meta:
        model = BloodPatientRequest

class PointsResource(resources.ModelResource):
    class Meta:
        model = Points

class ProductRequestResource(resources.ModelResource):
    class Meta:
        model = ProductRequest

# class ProductOrderContentResource(resources.ModelResource):
#     class Meta:
#         model = ProductOrderContent

# class CtScanRequestResource(resources.ModelResource):
#     class Meta:
#         model = CtScanRequest

# Admin classes
@admin.register(User)
class UserAdmin(ImportExportModelAdmin):
    resource_class = UserResource
    list_display = ('name', 'email', 'phone', 'verified', 'blood_type')
    search_fields = ('name', 'email', 'phone')
    list_filter = ('blood_type', 'verified')

@admin.register(Hospital)
class HospitalAdmin(ImportExportModelAdmin):
    resource_class = HospitalResource
    list_display = ('name', 'region', 'phone')
    search_fields = ('name', 'region')

@admin.register(Department)
class DepartmentAdmin(ImportExportModelAdmin):
    resource_class = DepartmentResource
    list_display = ('name','arabic_name')
    search_fields = ('name','arabic_name')

@admin.register(HospitalDepartment)
class HospitalDepartmentAdmin(ImportExportModelAdmin):
    resource_class = HospitalDepartmentResource

@admin.register(Doctor)
class DoctorAdmin(ImportExportModelAdmin):
    resource_class = DoctorResource
    list_display = ('name', 'department', 'hospital', 'price')
    search_fields = ('name', 'department__name', 'hospital__name')

@admin.register(ProductCategory)
class ProductCategoryAdmin(ImportExportModelAdmin):
    resource_class = ProductCategoryResource
    list_display = ('name','arabic_name')
    search_fields = ('name','arabic_name')

@admin.register(Product)
class ProductAdmin(ImportExportModelAdmin):
    resource_class = ProductResource
    list_display = ('name','arabic_name', 'hospital', 'price', 'quantity')
    search_fields = ('name', 'hospital__name')

@admin.register(BloodDonorRequest)
class BloodDonorRequestAdmin(ImportExportModelAdmin):
    resource_class = BloodDonorRequestResource
    list_display = ('user', 'hospital', 'blood_type', 'request_status')
    list_filter = ('blood_type', 'request_status')

@admin.register(BloodPatientRequest)
class BloodPatientRequestAdmin(ImportExportModelAdmin):
    resource_class = BloodPatientRequestResource
    list_display = ('user', 'hospital', 'blood_type', 'request_status')
    list_filter = ('blood_type', 'request_status')

@admin.register(Points)
class PointsAdmin(ImportExportModelAdmin):
    resource_class = PointsResource
    list_display = ('request', 'value')

@admin.register(ProductRequest)
class ProductRequestAdmin(ImportExportModelAdmin):
    resource_class = ProductRequestResource
    list_display = ('user', 'hospital', 'total_price', 'points_consumption')
    search_fields = ('user__name', 'hospital__name')

# @admin.register(ProductOrderContent)
# class ProductOrderContentAdmin(ImportExportModelAdmin):
#     resource_class = ProductOrderContentResource
#     list_display = ('request', 'product', 'quantity')

# @admin.register(CtScanRequest)
# class CtScanRequestAdmin(ImportExportModelAdmin):
#     resource_class = CtScanRequestResource
#     list_display = ('user', 'date')

