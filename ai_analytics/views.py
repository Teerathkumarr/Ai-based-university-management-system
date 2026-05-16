from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
import numpy as np
import joblib
import os
from django.conf import settings
from users.models import Notification

# Paths to the saved models
MODELS_DIR = os.path.join(settings.BASE_DIR, 'ml_models', 'saved')
GPA_MODEL_PATH = os.path.join(MODELS_DIR, 'gpa_predictor.joblib')
DROPOUT_MODEL_PATH = os.path.join(MODELS_DIR, 'dropout_classifier.joblib')

class GPAPredictionView(APIView):
    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.model = None
        try:
            self.model = joblib.load(GPA_MODEL_PATH)
        except Exception as e:
            print(f"Error loading GPA model: {e}")

    def post(self, request):
        if not self.model:
            return Response({"error": "GPA prediction model not loaded on server."}, status=503)

        data = request.data
        try:
            attendance = float(data.get('attendance_rate', 80))
            current_gpa = float(data.get('current_gpa', 3.0))
            credits = float(data.get('credits_completed', 10))
            
            features = np.array([[attendance, current_gpa, credits]])
            pred_gpa = self.model.predict(features)[0]
            
            # Clamp between 0 and 4.0
            pred_gpa = max(0.0, min(4.0, pred_gpa))
            
            return Response({"predicted_gpa": round(pred_gpa, 2)})
        except Exception as e:
            return Response({"error": str(e)}, status=400)


class DropoutRiskView(APIView):
    permission_classes = [IsAuthenticated]

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.model = None
        try:
            self.model = joblib.load(DROPOUT_MODEL_PATH)
        except Exception as e:
            print(f"Error loading Dropout model: {e}")

    def post(self, request):
        if not self.model:
            return Response({"error": "Dropout prediction model not loaded on server."}, status=503)

        data = request.data
        try:
            attendance = float(data.get('attendance_rate', 80))
            current_gpa = float(data.get('current_gpa', 3.0))
            failed_courses = float(data.get('failed_courses', 0))
            
            features = np.array([[attendance, current_gpa, failed_courses]])
            
            risk_class = self.model.predict(features)[0] # 0, 1, or 2
            
            probabilities = self.model.predict_proba(features)[0]
            risk_score = (probabilities[1] * 0.5) + (probabilities[2] * 1.0)
            
            labels = {0: "Low", 1: "Medium", 2: "High"}
            risk_str = labels.get(risk_class, "Unknown")
            
            # Trigger notification if risk is High or Medium
            if risk_class in [1, 2] and request.user.role == 'student':
                title = f"AI Alert: {risk_str} Dropout Risk Detected"
                message = f"Our AI systems have detected a {risk_str.lower()} risk of academic dropout based on your current trajectory (Attendance: {attendance}%, GPA: {current_gpa}). Please reach out to your academic advisor immediately."
                
                if not Notification.objects.filter(user=request.user, title=title, is_read=False).exists():
                    Notification.objects.create(
                        user=request.user, title=title, message=message, type="danger" if risk_class == 2 else "warning"
                    )
            
            return Response({
                "risk_level": risk_str,
                "probability": risk_score
            })
        except Exception as e:
            return Response({"error": str(e)}, status=400)
