from allauth.account.forms import SignupForm
from django.contrib.auth.models import Group

from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['author', 'p_title', 'p_content',]
        labels = {'author': 'Автор', 'p_title':'Заголовок', 'p_content':'Текс публикации',}

class BasicSignupForm(SignupForm):
    def save(self, request):
        user = super().save(request)
        common_group = Group.objects.get(name='common')
        common_group.user_set.add(user)
        return user
        
