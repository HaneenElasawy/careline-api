@echo off

REM Check if virtual environment exists
if not exist venv (
    echo Creating virtual environment...
    python -m venv venv
)

REM Activate virtual environment
echo Activating virtual environment...
call venv\Scripts\activate

REM Set static IP address
set STATIC_IP=192.168.1.100
set SUBNET_MASK=255.255.255.0
set GATEWAY=192.168.1.1
set DNS1=8.8.8.8
set DNS2=8.8.4.4

echo Setting static IP address...
netsh interface ip set address name="Ethernet" static %STATIC_IP% %SUBNET_MASK% %GATEWAY%
netsh interface ip set dns name="Ethernet" static %DNS1%
netsh interface ip add dns name="Ethernet" %DNS2% index=2

REM Check if requirements.txt exists and install dependencies
if exist requirements.txt (
    echo Installing requirements...
    pip install -r requirements.txt
) else (
    echo requirements.txt not found! Please create one.
    exit /b 1
)

REM Run migrations
echo Running makemigrations...
python manage.py makemigrations

echo Running migrate...
python manage.py migrate

REM Create superuser with predefined credentials
python -c "from django.contrib.auth import get_user_model; User = get_user_model(); exit(0) if User.objects.filter(username='admin').exists() else exit(1)"
if %ERRORLEVEL% neq 0 (
    echo Creating superuser...
    python -c "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser('admin', '', 'admin')"
) else (
    echo Superuser already exists.
)

REM Run server with fixed IP address
set PORT=8000
echo Starting Django server at http://%STATIC_IP%:%PORT%
python manage.py runserver %STATIC_IP%:%PORT%
