from rest_framework import serializers
from .models import *

# Serializers
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = '__all__'

class HospitalSerializer(serializers.ModelSerializer):
    class Meta:
        model = Hospital
        fields = '__all__'

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'

class HospitalDepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = HospitalDepartment
        fields = '__all__'

class DoctorSerializer(serializers.ModelSerializer):
    hospital = serializers.CharField(source='hospital.name', read_only=True)
    department = serializers.CharField(source='department.name', read_only=True)
    class Meta:
        model = Doctor
        fields = '__all__'

class ProductCategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductCategory
        fields = '__all__'

class ProductSerializer(serializers.ModelSerializer):
    product_category = serializers.CharField(source='product_category.name', read_only=True)
    class Meta:
        model = Product
        fields = '__all__'

class BloodDonorRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodDonorRequest
        fields = '__all__'

class BloodPatientRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = BloodPatientRequest
        fields = '__all__'

class PointsSerializer(serializers.ModelSerializer):
    class Meta:
        model = Points
        fields = '__all__'

class ProductRequestSerializer(serializers.ModelSerializer):
    class Meta:
        model = ProductRequest
        fields = '__all__'

# class ProductOrderContentSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = ProductOrderContent
#         fields = '__all__'

# class CtScanRequestSerializer(serializers.ModelSerializer):
#     class Meta:
#         model = CtScanRequest
#         fields = '__all__'