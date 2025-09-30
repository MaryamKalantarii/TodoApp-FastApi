from rest_framework import serializers
from django.contrib.auth import get_user_model
from .models import TodoList , TodoDetail


class TodoListSerializer(serializers.ModelSerializer):
    class Meta:
        model=TodoList
        fields='__all__'

class TodoDetailSerializer(serializers.ModelSerializer):
    class Meta:
        model=TodoDetail
        fields='__all__'

class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model=get_user_model()
        fields=('id','username')