from rest_framework import serializers
from .models import Owner, Cat

class OwnerSerializer(serializers.ModelSerializer):
    class Meta:
        model = Owner
        fields = ('first_name', 'last_name')
        read_only_fields = ('cats',) 

class CatSerializer(serializers.ModelSerializer):
    class Meta:
        model = Cat
        fields = ('id', 'name', 'color', 'birth_year', 'owner')