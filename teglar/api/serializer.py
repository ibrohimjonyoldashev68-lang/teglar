from rest_framework import serializers
from .models import Teg

class TegSerializer(serializers.ModelSerializer):
    class Meta:
        model = Teg
        fields = "__all__"