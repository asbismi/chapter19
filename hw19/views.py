from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from rest_framework_simplejwt.tokens import RefreshToken


@api_view(['POST'])
def register(request):
    name = request.data.get('name')
    password = request.data.get('password')

    if not name or not password:
        return Response(
            {"error": "Name and password are required"},
            status=status.HTTP_400_BAD_REQUEST
        )

    if User.objects.filter(username=name).exists():
        return Response(
            {"error": "User already exists"},
            status=status.HTTP_400_BAD_REQUEST
        )

    user = User.objects.create_user(username=name, password=password)

    return Response(
        {"message": "Account created successfully"},
        status=status.HTTP_201_CREATED
    )


@api_view(['POST'])
def login(request):
    name = request.data.get('name')
    password = request.data.get('password')

    user = authenticate(username=name, password=password)

    if user is None:
        return Response(
            {"error": "Invalid credentials"},
            status=status.HTTP_400_BAD_REQUEST
        )

    refresh = RefreshToken.for_user(user)
    access_token = str(refresh.access_token)

    return Response({
        "name": user.username,
        "token": access_token
    })
