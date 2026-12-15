from django.contrib.auth.models import User
from django.shortcuts import redirect
from django.contrib.auth.models import Group
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, PermissionRequiredMixin
from django.views.generic import ListView, DetailView
from django.views.generic import CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from .forms import PostForm
from .filters import PostFilter
from .models import Post

class ProfileUpdate(LoginRequiredMixin, UpdateView):
    model = User
    fields = ['username', 'first_name', 'last_name', 'email']
    template_name = 'profile_edit.html'
    success_url = reverse_lazy('posts')

    def get_object(self, queryset=None):
        return self.request.user

class PostsList(ListView):
    model = Post
    ordering = '-p_time'
    template_name = 'posts.html'
    context_object_name = 'posts'
    paginate_by = 10

    def get_queryset(self):
        queryset = super().get_queryset()
        self.filterset = PostFilter(self.request.GET, queryset)
        return self.filterset.qs

    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['filterset'] = self.filterset
        context['is_not_author'] = not self.request.user.groups.filter(name='authors').exists()
        return context

class PostDetail(DetailView):
    model = Post
    template_name = 'post.html'
    context_object_name = 'post'

# Создание
class NewsCreate(PermissionRequiredMixin, CreateView):
    permission_required = ('Newsportal.add_post',)       
    form_class = PostForm
    model = Post
    template_name = 'post_create.html'
    success_url = reverse_lazy('posts')

    def form_valid(self, form):
        post = form.save(commit=False)
        post.genre_sel = 'NE'
        return super().form_valid(form)


class ArticleCreate(PermissionRequiredMixin, CreateView):
    permission_required = ('Newsportal.add_post',)
    form_class = PostForm
    model = Post
    template_name = 'post_create.html'
    success_url = reverse_lazy('posts')

    def form_valid(self, form):
        post = form.save(commit=False)
        post.genre_sel = 'AR'
        return super().form_valid(form)


# Редактирование
class NewsUpdate(PermissionRequiredMixin, UpdateView):
    permission_required = ('Newsportal.change_post',)
    form_class = PostForm
    model = Post
    template_name = 'post_edit.html'
    success_url = reverse_lazy('posts')

    def get_queryset(self):
        return super().get_queryset().filter(genre_sel='NE')


class ArticleUpdate(PermissionRequiredMixin, UpdateView):
    permission_required = ('Newsportal.change_post',)
    form_class = PostForm
    model = Post
    template_name = 'post_edit.html'
    success_url = reverse_lazy('posts')

    def get_queryset(self):
        return super().get_queryset().filter(genre_sel='AR')


# Удаление
class NewsDelete(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'post_delete.html'
    success_url = reverse_lazy('posts')

    def get_queryset(self):
        return super().get_queryset().filter(genre_sel='NE')


class ArticleDelete(LoginRequiredMixin, DeleteView):
    model = Post
    template_name = 'post_delete.html'
    success_url = reverse_lazy('posts')

    def get_queryset(self):
        return super().get_queryset().filter(genre_sel='AR')

@login_required
def upgrade_me(request):
    user = request.user
    authors_group = Group.objects.get(name='authors')
    if not request.user.groups.filter(name='authors').exists():
        authors_group.user_set.add(user)
    return redirect('/publications/')
# Create your views here.

