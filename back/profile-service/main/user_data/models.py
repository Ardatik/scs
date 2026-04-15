# back/profile-service/main/user_data/models.py
from django.db import models


class UserProfile(models.Model):
    ROLE_CHOICES = [
        ("schooler", "Школьник"),
        ("student", "Студент"),
    ]

    mail = models.EmailField(unique=True, verbose_name="Электронная почта")
    first_name = models.CharField(
        max_length=100, null=True, blank=True, verbose_name="Имя"
    )
    second_name = models.CharField(
        max_length=100, null=True, blank=True, verbose_name="Отчество"
    )
    family = models.CharField(
        max_length=100, null=True, blank=True, verbose_name="Фамилия"
    )
    birth_date = models.DateField(null=True, blank=True, verbose_name="Дата рождения")
    created_at = models.DateTimeField(
        auto_now_add=True, null=True, verbose_name="Дата создания аккаунта"
    )
    role = models.CharField(
        max_length=20, choices=ROLE_CHOICES, null=True, blank=True, verbose_name="Роль"
    )
    city_region = models.CharField(
        max_length=100, null=True, blank=True, verbose_name="Город (регион)"
    )
    is_deleted = models.BooleanField(default=False, verbose_name="Удалён")

    def __str__(self):
        if self.family or self.first_name or self.second_name:
            return f"{self.family} {self.first_name} {self.second_name}".strip()
        return self.mail

    class Meta:
        verbose_name = "Профиль пользователя"
