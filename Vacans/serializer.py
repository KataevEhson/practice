from rest_framework.serializers import ModelSerializer
from .models import *



class Vacansy_serializer(ModelSerializer):
    class Meta:
        model = Vacansy
        fields = ['id', 'category', 'salary', 'title', 'description', 'company_name']






class Aplication_serializer(ModelSerializer):
    class Meta:
        model = Aplication
        fields = ['id', 'user_id', 'vacansy_id', 'description', 'status']





