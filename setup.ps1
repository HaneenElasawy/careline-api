# # Check if virtual environment exists
# if (!(Test-Path "venv")) {
#     Write-Host "Creating virtual environment..."
#     python -m venv venv
# }

# # Activate virtual environment
# Write-Host "Activating virtual environment..."
# .\venv\Scripts\Activate

# # Check if requirements.txt exists and install dependencies
# if (Test-Path "requirements.txt") {
#     Write-Host "Installing requirements..."
#     pip install -r requirements.txt
# } else {
#     Write-Host "requirements.txt not found! Please create one."
#     exit
# }

# # Run migrations
# Write-Host "Running makemigrations..."
# python manage.py makemigrations

# Write-Host "Running migrate..."
# python manage.py migrate

# # Create superuser with predefined credentials
# # $adminCheck = python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); exit(0) if User.objects.filter(username='admin').exists() else exit(1)"

# if ($LASTEXITCODE -ne 0) {
#     Write-Host "Creating superuser..."
#     python manage.py shell -c "from django.contrib.auth import get_user_model; User = get_user_model(); User.objects.create_superuser('admin', '', 'admin')"
# } else {
#     Write-Host "Superuser already exists."
# }

# # Run server with fixed IP address
# $fixedIP = "0.0.0.0"  # Change this to your desired IP
# $port = "8000"
# Write-Host "Starting Django server at http://$fixedIP:$port"
# python manage.py runserver $fixedIP`:$port

# Write-Host "Setup completed successfully!"
