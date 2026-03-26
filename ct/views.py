import torch
import os
from io import BytesIO
from PIL import Image
import matplotlib
import matplotlib.pyplot as plt
from rest_framework.decorators import api_view, parser_classes
from rest_framework.response import Response
from rest_framework.parsers import MultiPartParser
from efficientnet_pytorch import EfficientNet
import torchvision.transforms as transforms
from django.conf import settings

# Use a non-GUI backend for Matplotlib (important for server environments)
matplotlib.use('Agg')

# Ensure media directory exists
RESULTS_DIR = os.path.join(settings.MEDIA_ROOT, 'results')
os.makedirs(RESULTS_DIR, exist_ok=True)

# Load Pretrained Model
MODEL_PATH = os.path.abspath("ct/brain_tumor_model.pth")

if not os.path.exists(MODEL_PATH):
    raise FileNotFoundError(f"Model file not found at {MODEL_PATH}")

model = EfficientNet.from_pretrained('efficientnet-b0', num_classes=4)
model.load_state_dict(torch.load(MODEL_PATH, map_location='cpu'))
model.eval()

# Define Image Transformations
transform = transforms.Compose([
    transforms.Resize((224, 224)),
    transforms.ToTensor(),
    transforms.Normalize([0.485, 0.456, 0.406], [0.229, 0.224, 0.225])
])

# Class labels
CLASS_LABELS = ['glioma_tumor', 'meningioma_tumor', 'no_tumor', 'pituitary_tumor']

# Function to classify image
def predict_image(img):
    try:
        img = transform(img).unsqueeze(0)  # Apply transformations and add batch dimension
        with torch.no_grad():
            output = model(img)
            _, predicted = torch.max(output, 1)
        return CLASS_LABELS[predicted.item()]
    except Exception:
        return None

# API Endpoint to classify uploaded image and return the saved image
@api_view(["POST"])
@parser_classes([MultiPartParser])
def classify_brain_tumor(request):
    if 'image' not in request.FILES:
        return Response({"error": "Image file is required"}, status=400)

    try:
        # Load and process the uploaded image
        uploaded_file = request.FILES['image']
        img = Image.open(uploaded_file).convert("RGB")  # Convert to RGB

        # Get prediction
        prediction = predict_image(img)
        if not prediction:
            return Response({"error": "Model failed to process image"}, status=500)

        # Create a figure and save the result image
        plt.figure(figsize=(5, 5))
        plt.imshow(img)
        plt.title(f"Prediction: {prediction}")
        plt.axis('off')

        # Save image to backend
        result_filename = f"result_{uploaded_file.name.split('.')[0]}.png"
        result_path = os.path.join(RESULTS_DIR, result_filename)
        plt.savefig(result_path, format="png", bbox_inches='tight')

        # Return image URL
        image_url = f"{settings.MEDIA_URL}results/{result_filename}"

        return Response({
            "prediction": prediction,
            "image_url": request.build_absolute_uri(image_url)
        })

    except Exception as e:
        return Response({"error": f"Error processing image: {str(e)}"}, status=500)
