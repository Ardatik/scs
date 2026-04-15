from django.urls import path
from user_data.views import UserProfileGet

urlpatterns = [
    path("data-user/", UserProfileGet.as_view()),
]
