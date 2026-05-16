from django.urls import path
from .views import GPAPredictionView, DropoutRiskView

urlpatterns = [
    path('predict-gpa/', GPAPredictionView.as_view(), name='predict-gpa'),
    path('predict-dropout/', DropoutRiskView.as_view(), name='predict-dropout'),
]
