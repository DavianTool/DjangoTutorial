from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['author', 'p_title', 'p_content',]
        labels = { 'author': 'Автор', 'p_title':'Заголовок', 'p_content':'Текс публикации',}
        
