from rest_framework import serializers
from .models import User, Organization

class OrganizationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Organization
        fields = ['id', 'name']

class UserSerializer(serializers.ModelSerializer):
    organization = OrganizationSerializer(read_only=True)
    class Meta:
        model = User
        fields = ['id', 'email', 'role', 'organization']

class RegisterSerializer(serializers.ModelSerializer):
    organization_name = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['email', 'password', 'organization_name']

    def create(self, validated_data):
        org_name = validated_data.pop('organization_name')
        org = Organization.objects.create(name=org_name)
        user = User.objects.create_user(
            email = validated_data['email'],
            password=validated_data['password'],
            role = 'owner',
            organization=org
        )
        return user
    
class EmployeeSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)
    class Meta:
        model = User
        fields = ['id', 'email', 'password', 'role']
        read_only_fields = ['role']

    def create(self, validated_data):
        request = self.context.get('request')
        org = request.user.organization
        user = User.objects.create_user(
            email=validated_data['email'],
            password=validated_data['password'],
            role='employee',
            organization=org
        )
        return user