from django.contrib import admin
from .models import TodoList , TodoDetail
# Register your models here.

@admin.register(TodoList)
class TodoListAdmin(admin.ModelAdmin):
    list_display=['title','created_at','user','status']
    list_editable=['status']
    list_filter=['user','created_at']
    search_fields=['title']
    


@admin.register(TodoDetail)
class TodoDetailAdmin(admin.ModelAdmin):
    list_display=['todo','updated_at']
    list_filter=['updated_at']
    search_fields=['todo']
