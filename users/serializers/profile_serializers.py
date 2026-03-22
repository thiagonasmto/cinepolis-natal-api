from rest_framework import serializers

class ProfileSerializer(serializers.Serializer):
    user = serializers.CharField()