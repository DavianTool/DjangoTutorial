from django.db import models
from django.contrib.auth.models import User
from django.db.models import Sum

class Author(models.Model):
    userAuthor = models.OneToOneField(User, on_delete = models.CASCADE)
    u_raiting = models.IntegerField(default = 0)

    def update_raiting(self):
        common_p_raiting = Post.objects.filter(author_id = self.userAuthor_id).aggregate(Sum('p_raiting'))['p_raiting__sum'] * 3
        common_c_raiting = Comment.objects.filter(user_id = self.userAuthor_id).aggregate(Sum('c_raiting'))['c_raiting__sum']
        common_ca_raiting = Comment.objects.filter(_post_id__author_id = self.userAuthor_id).aggregate(Sum('c_raiting'))['c_raiting__sum']
        self.u_raiting = common_ca_raiting + common_p_raiting + common_c_raiting
        print(f'Рейтинг пользователя "{self.userAuthor}": {self.u_raiting}')
        self.save()

    def __str__(self):
        return self.userAuthor.username

class Category(models.Model):
    c_name = models.CharField(unique = True)

class Post(models.Model):
    article = 'AR'
    news = 'NE'

    GENRE = {
        ('AR', 'Статья'),
        ('NE', 'Новость'),
        }
    
    p_title = models.CharField(max_length = 255)
    p_content = models.TextField()
    p_raiting = models.IntegerField(default = 0)
    genre_sel = models.CharField(max_length = 2, choices = GENRE)
    p_time = models.DateTimeField(auto_now_add = True)
    author = models.ForeignKey(Author, on_delete = models.CASCADE)
    category = models.ManyToManyField(Category, through = 'postcategory')

    def preview(self):
         return f'{self.p_content[0: 125]}...\n'

    def like(self):
        self.p_raiting += 1
        self.save()

    def dislike(self):
        if self.p_raiting > 0:
            self.p_raiting -= 1
            self.save()
        else:
            self.p_raiting = 0
            self.save()

    def __str__(self):
        return f'{self.p_title.title()}: {self.p_content.title()}'

class PostCategory(models.Model):
    post_c = models.ForeignKey(Post, on_delete = models.CASCADE)
    category_p = models.ForeignKey(Category, on_delete = models.CASCADE)

class Comment(models.Model):
    c_text = models.TextField()
    c_time = models.DateTimeField(auto_now_add = True)
    c_raiting = models.IntegerField(default = 0)
    user = models.ForeignKey(User, on_delete = models.CASCADE)
    _post = models.ForeignKey(Post, on_delete = models.CASCADE)
    
    def like(self):
        self.c_raiting += 1
        self.save()

    def dislike(self):
        if self.c_raiting > 0:
            self.c_raiting -= 1
            self.save()
        else:
            self.c_raiting = 0
            self.save()

