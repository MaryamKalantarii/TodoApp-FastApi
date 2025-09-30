from django.shortcuts import render
from django.contrib.auth import get_user_model
from rest_framework import viewsets
from .serializers import TodoListSerializer , TodoDetailSerializer , UserSerializer
from .permissions import IsAuthenticationOrReadOnly
from .models import TodoList , TodoDetail
# Create your views here.

class TodoListView(viewsets.ModelViewSet):
    permission_classes=[IsAuthenticationOrReadOnly]
    queryset=TodoList.objects.all()
    serializer_class=TodoListSerializer

class TodoDetailView(viewsets.ModelViewSet):
    permission_classes=[IsAuthenticationOrReadOnly]
    queryset=TodoDetail.objects.all()
    serializer_class=TodoDetailSerializer

class UserView(viewsets.ModelViewSet):
    queryset=get_user_model().objects.all
    serializer_class=UserSerializer