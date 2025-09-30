from django.test import TestCase
from django.contrib.auth.models import User
from .models import TodoList , TodoDetail
# Create your tests here.

class TodoListTest(TestCase):
    @classmethod
    def setUpTestData(cls):
        testuser=User.objects.create_user(
            username='testuser' , password='asd123'
        )
        testuser.save()
        todolist=TodoList.objects.create(
            title='title test' , user=testuser 
        )
        todolist.save()

    def test_todo_list(self):
        list=TodoList.objects.get(id=1)
        title=f'{list.title}'
        user=f'{list.user}'
        self.assertEqual(title,'title test')
        self.assertEqual(user, 'testuser')


class TodoDetailTest(TestCase):

    @classmethod
    def setUpTestData(cls):
       testuser=User.objects.create_user(
           username='testuser' , password='asd123'
       )
       testuser.save()

       testtodo=TodoList.objects.create(
           title='test title' , user=testuser
       )
       testtodo.save()

       tododetail=TodoDetail.objects.create(
           todo=testtodo , body='body test'
       )
       tododetail.save()

    def test_todo_detail(self):
        detail=TodoDetail.objects.get(id=1)
        todo=f'{detail.todo}'
        body=f'{detail.body}'
        self.assertEqual(todo,todo)
        self.assertEqual(body,'body test')