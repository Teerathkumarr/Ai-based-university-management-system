from django.test import TestCase
from django.urls import reverse
from rest_framework.test import APIClient
from rest_framework import status
from users.models import CustomUser
from unittest.mock import patch, MagicMock

class MLAnalyticsTests(TestCase):
    def setUp(self):
        self.client = APIClient()
        self.student = CustomUser.objects.create_user(
            username='ai_student',
            password='password123',
            role='student'
        )
        # Auth token
        token_res = self.client.post(reverse('token_obtain_pair'), {
            'username': 'ai_student',
            'password': 'password123'
        })
        self.client.credentials(HTTP_AUTHORIZATION='Bearer ' + token_res.data['access'])

    @patch('ai_analytics.views.joblib.load')
    def test_gpa_prediction_endpoint(self, mock_load):
        # Mock the scikit-learn model behavior
        mock_model = MagicMock()
        mock_model.predict.return_value = [3.45]
        mock_load.return_value = mock_model
        
        # In testing environment, views might have already loaded the model statically.
        # But our views construct in __init__, so we can patch earlier if needed, 
        # or just test the response assuming the real model is loaded.
        
        # Testing with Real Model (since it exists in ml_models/saved):
        response = self.client.post(reverse('predict-gpa'), {
            'attendance_rate': 90,
            'current_gpa': 3.2,
            'credits_completed': 45
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('predicted_gpa', response.data)
        self.assertTrue(isinstance(response.data['predicted_gpa'], float))

    def test_dropout_risk_endpoint(self):
        response = self.client.post(reverse('predict-dropout'), {
            'attendance_rate': 40,
            'current_gpa': 1.5,
            'failed_courses': 3
        }, format='json')
        
        self.assertEqual(response.status_code, status.HTTP_200_OK)
        self.assertIn('risk_level', response.data)
        self.assertIn('probability', response.data)
