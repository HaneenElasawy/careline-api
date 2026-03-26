
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework import viewsets, status, filters
from rest_framework.response import Response
from rest_framework.decorators import action
from rest_framework.permissions import IsAuthenticated
from rest_framework.authentication import SessionAuthentication, TokenAuthentication
from rest_framework_simplejwt.authentication import JWTAuthentication
from rest_framework_simplejwt.tokens import RefreshToken
from django.contrib.auth.hashers import make_password, check_password
from django.contrib.auth.models import update_last_login
from rest_framework.decorators import api_view
from django.db.models import ImageField
from django.db.models import Sum


from api.functions import get_filter_fields
from .models import *
from .serializers import *

# User ViewSet
class UserViewSet(viewsets.ModelViewSet):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    # authentication_classes = [JWTAuthentication, SessionAuthentication, TokenAuthentication]
    # permission_classes = [IsAuthenticated]
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'email', 'phone']
    ordering_fields = ['name', 'email']




@api_view(['POST'])
def login(request):
    email = request.data.get('email')
    password = request.data.get('password')
    
    try:
        user = User.objects.get(email=email)
        if check_password(password, user.password):
            refresh = RefreshToken.for_user(user)
            # Update last login manually
            user.update_last_login()
            return Response({
                'refresh': str(refresh),
                'access': str(refresh.access_token),
                'user_id' : user.pk
            })
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
    except User.DoesNotExist:
        return Response({'error': 'User not found'}, status=status.HTTP_404_NOT_FOUND)
    
@api_view(['POST'])
def signup(request):
    data = request.data
    data['password'] = make_password(data['password'])
    serializer = UserSerializer(data=data)
    if serializer.is_valid():
        user = serializer.save()
        return Response({'message': 'User created successfully'}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)  


# Generic ViewSet for CRUD operations
class BaseViewSet(viewsets.ModelViewSet):
    # authentication_classes = [JWTAuthentication, SessionAuthentication, TokenAuthentication]
    # permission_classes = [IsAuthenticated]
    # filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    filter_backends=[DjangoFilterBackend]

# Done
class HospitalViewSet(BaseViewSet):
    queryset = Hospital.objects.all()
    serializer_class = HospitalSerializer
    search_fields = ['name', 'region']
    ordering_fields = ['name', 'region']
    filterset_fields= get_filter_fields(Hospital)

# done
class DepartmentViewSet(BaseViewSet):
    queryset = Department.objects.all()
    serializer_class = DepartmentSerializer
    search_fields = ['name']
    filterset_fields= get_filter_fields(Department)
    ordering_fields = ['name']

#inprogress
class HospitalDepartmentViewSet(BaseViewSet):
    queryset = HospitalDepartment.objects.all()
    serializer_class = HospitalDepartmentSerializer
    filterset_fields= get_filter_fields(HospitalDepartment)


#inprogress
class DoctorViewSet(BaseViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    search_fields = ['name', 'education_level']
    ordering_fields = ['name', 'age', 'price']
    filterset_fields= get_filter_fields(Doctor)
    
#inprogress
class ProductCategoryViewSet(BaseViewSet):
    queryset = ProductCategory.objects.all()
    serializer_class = ProductCategorySerializer
    search_fields = ['name']
    ordering_fields = ['name']
    filterset_fields= get_filter_fields(ProductCategory)

#inprogress
class ProductViewSet(BaseViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializer
    search_fields = ['name', 'description']
    ordering_fields = ['price', 'quantity']
    filterset_fields= get_filter_fields(Product)

#inprogress
class BloodDonorRequestViewSet(BaseViewSet):
    queryset = BloodDonorRequest.objects.all()
    serializer_class = BloodDonorRequestSerializer
    search_fields = ['blood_type', 'request_status']
    ordering_fields = ['date']
    filterset_fields= get_filter_fields(BloodDonorRequest)

#inprogress
class BloodPatientRequestViewSet(BaseViewSet):
    queryset = BloodPatientRequest.objects.all()
    serializer_class = BloodPatientRequestSerializer
    search_fields = ['blood_type', 'request_status']
    ordering_fields = ['date']
    filterset_fields= get_filter_fields(BloodPatientRequest)
    
#inprogress
class PointsViewSet(BaseViewSet):
    queryset = Points.objects.all()
    serializer_class = PointsSerializer
    ordering_fields = ['value']
    filterset_fields= get_filter_fields(Points)

#inprogress   
class ProductRequestViewSet(BaseViewSet):
    queryset = ProductRequest.objects.all()
    serializer_class = ProductRequestSerializer
    ordering_fields = ['total_price', 'points_consumption']
    filterset_fields= get_filter_fields(ProductRequest)

@api_view()
def blood_bank(request):
    # Fetch all hospitals and completed blood donor requests
    hospitals = Hospital.objects.all()
    done_requests = BloodDonorRequest.objects.filter(request_status='Done')

    # Aggregate blood donation quantities by hospital and blood type
    grouped = done_requests.values('hospital__name', 'blood_type').annotate(total_quantity=Sum('quantity'))

    # Initialize result dictionary for all blood types
    blood_types = ["A+", "A-", "B+", "B-", "O+", "O-", "AB+", "AB-"]
    result = {blood_type: 0 for blood_type in blood_types}

    # Populate the result dictionary with aggregated data
    for entry in grouped:
        blood_type = entry['blood_type']
        if blood_type in result:
            result[blood_type] += entry['total_quantity']
    
    print(grouped)

    return Response({'total':result,'total_with_hospital':grouped})
# #inprogress
# class ProductOrderContentViewSet(BaseViewSet):
#     queryset = ProductOrderContent.objects.all()
#     serializer_class = ProductOrderContentSerializer
#     filterset_fields= get_filter_fields(ProductOrderContent)
    
# #inprogress
# class CtScanRequestViewSet(BaseViewSet):
#     queryset = CtScanRequest.objects.all()
#     serializer_class = CtScanRequestSerializer
#     filterset_fields= get_filter_fields(CtScanRequest)
