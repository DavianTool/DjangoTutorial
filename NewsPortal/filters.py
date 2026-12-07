from django_filters import FilterSet, CharFilter, DateFilter, ModelChoiceFilter
from django import forms
from .models import Post, Author

class PostFilter(FilterSet):
    p_title = CharFilter(
            field_name = 'p_title',
            lookup_expr = 'icontains',
            label = 'Заголовок поста')
    
   # Если авторов не много, то можно использовать выпадающий список.
   # author = ModelChoiceFilter(
   #         field_name = 'author',
   #         queryset = Author.objects.all(),
   #         label = 'Имя автора',
   #         empty_label = 'Все авторы',
   #         )
   # При использовании вышеописанного способа, 5 строчек ниже нужно закомментировать, а 6 строчек выше раскомментировать
    author = CharFilter(
        field_name='author__userAuthor__username',
        lookup_expr='icontains',
        label='Имя автора',
    )
    p_time = DateFilter(
            field_name = 'p_time',
            lookup_expr = 'date__gte',
            label = 'Опубликовано после',
            widget = forms.DateInput(attrs={'type': 'date'}),
            )
    class Meta:
        model = Post
        fields = ['p_title', 'p_time'] 
