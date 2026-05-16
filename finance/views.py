from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import FeeInvoice, Payment
from .serializers import FeeInvoiceSerializer, PaymentSerializer

class FeeInvoiceViewSet(viewsets.ModelViewSet):
    queryset = FeeInvoice.objects.all().select_related('student', 'semester')
    serializer_class = FeeInvoiceSerializer
    permission_classes = [IsAuthenticated]

    def partial_update(self, request, *args, **kwargs):
        kwargs['partial'] = True
        return self.update(request, *args, **kwargs)

class PaymentViewSet(viewsets.ModelViewSet):
    queryset = Payment.objects.all()
    serializer_class = PaymentSerializer
    permission_classes = [IsAuthenticated]
