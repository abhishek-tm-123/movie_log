from rest_framework import serializers


from django.contrib.auth.models import User


class AdminSerializer(serializers.ModelSerializer):
    
    class Meta:
        
        model = User
        
        fields = ["id","username","email","password"]
        
        read_only_fields = ["id"]
        
    def create(self, validated_data):
        return User.objects.create_superuser(**validated_data)
    