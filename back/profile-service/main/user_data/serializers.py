from rest_framework import serializers
from user_data.models import UserProfile


class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserProfile
        fields = "__all__"

    def validate_mail(self, value):
        # Проверка уникальности только при создании
        if self.instance is None:
            if UserProfile.objects.filter(mail=value).exists():
                raise serializers.ValidationError(
                    "Пользователь с таким email уже существует."
                )
        return value
