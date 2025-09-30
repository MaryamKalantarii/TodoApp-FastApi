from django.db import models
from django.utils.translation import gettext_lazy as _
from django.contrib.auth.models import User
# Create your models here.

class TodoList(models.Model):
    STATUS=[
        ('active','Active'),
        ('not-active','Not-Active')
    ]
    title=models.CharField(_("عنوان"), max_length=50)
    created_at=models.DateTimeField(_("زمان ایجاد"), auto_now_add=True)
    user=models.ForeignKey(User, verbose_name=_("کاربر"), on_delete=models.CASCADE )
    status=models.CharField(_("وضعیت"), max_length=50 , choices=STATUS, default='not-active')

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = _("لیست وظیفه")
        verbose_name_plural = _("لیست وظایف")
    
    

class TodoDetail(models.Model):
    todo=models.ForeignKey("TodoList", verbose_name=_("وظیفه"), on_delete=models.CASCADE , related_name='detail')
    body=models.TextField(_("شرح"))
    updated_at=models.DateTimeField(_("زمان بازنویسی"), auto_now=True)



    class Meta:
        verbose_name = _("جزییات وظیفه")
        verbose_name_plural = _("جزییات وظایف")

