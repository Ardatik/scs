from rest_framework.views import APIView
from rest_framework import status
from rest_framework.response import Response
from user_data.models import UserProfile
from user_data.serializers import UserProfileSerializer


class UserProfileGet(APIView):
    model = UserProfile
    serializer_class = UserProfileSerializer

    def get(self, request):
        mail = request.query_params.get("mail")

        if not mail:
            return Response(
                {"error": 'Параметр "mail" обязателен.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        profile = self.model.objects.filter(mail=mail, is_deleted=False).first()
        if not profile:
            return Response(
                {"error": "Профиль не найден."}, status=status.HTTP_404_NOT_FOUND
            )
        serializer = self.serializer_class(profile)
        return Response(serializer.data, status=status.HTTP_200_OK)

    def post(self, request):
        mail = request.data.get("mail")
        if not mail:
            return Response(
                {"error": 'Параметр "mail" обязателен.'},
                status=status.HTTP_400_BAD_REQUEST,
            )
        profile = self.model.objects.filter(mail=mail).first()
        serializer = self.serializer_class(instance=profile, data=request.data)
        serializer.is_valid(raise_exception=True)
        serializer.save()

        response_serializer = self.serializer_class(serializer.instance)
        status_code = status.HTTP_200_OK if profile else status.HTTP_201_CREATED

        return Response(response_serializer.data, status=status_code)
