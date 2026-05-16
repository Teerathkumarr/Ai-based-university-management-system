from rest_framework import serializers
from .models import FeeInvoice, Payment

class PaymentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Payment
        fields = '__all__'

class FeeInvoiceSerializer(serializers.ModelSerializer):
    payments = PaymentSerializer(many=True, read_only=True)
    student_name = serializers.CharField(source='student.username', read_only=True)
    semester_name = serializers.CharField(source='semester.name', read_only=True)
    student_display = serializers.SerializerMethodField(read_only=True)

    def get_student_display(self, obj):
        u = obj.student
        full = f"{u.first_name} {u.last_name}".strip()
        return full if full else u.username

    class Meta:
        model = FeeInvoice
        fields = ('id', 'student', 'student_name', 'student_display', 'semester', 'semester_name',
                  'amount', 'issue_date', 'due_date', 'status', 'description', 'payments')
        read_only_fields = ('issue_date', 'student_name', 'semester_name', 'student_display', 'payments')
