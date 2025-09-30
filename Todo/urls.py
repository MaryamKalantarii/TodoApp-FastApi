from django.urls import path
from rest_framework.routers import SimpleRouter
from . import views

router= SimpleRouter()
router.register('',views.TodoListView, basename='todo-list')
router.register('<int:pk>/',views.TodoDetailView, basename='todo-detail')

urlpatterns = router.urls
