from django.db import models
from django.db.models import Avg, Count
from django.utils.text import slugify
from django.core.validators import MinValueValidator, MaxValueValidator


class Category(models.Model):
    name = models.CharField(max_length=50)
    slug = models.SlugField(unique=True, blank=True)

    def save(self, *args, **kwargs):
        if not self.slug:
            self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    def __str__(self):
        return self.name


class Game(models.Model):
    title = models.CharField(max_length=200)
    slug = models.SlugField(unique=True, blank=True)
    release_date = models.DateField(null=True, blank=True)
    score = models.DecimalField(max_digits=4, decimal_places=2)
    size = models.CharField(max_length=10)
    language = models.CharField(max_length=100)
    review = models.IntegerField(null=True)
    short_description = models.TextField(null=True, blank=True)
    description = models.TextField(null=True, blank=True)
    cover_image = models.ImageField(upload_to='static/game_page/images/Gameimg', null=True, blank=True)
    download_link = models.URLField(max_length=500)
    created_at = models.DateTimeField(auto_now_add=True)
    categories = models.ManyToManyField(Category, related_name='games', blank=True)

    def save(self, *args, **kwargs):
        if not self.slug or self.slug.strip() == '':
            self.slug = slugify(self.title)

        super().save(*args, **kwargs)

    def __str__(self):
        return self.title

    def average_score(self):
        return self.scores.aggregate(avg=Avg('score'))['avg'] or 0

    def score_count(self):
        return self.scores.aggregate(count=Count('id'))['count']
class ProfileUser(models.Model):
    username = models.CharField(max_length=50, unique=True)
    first_name = models.CharField(max_length=50)
    last_name = models.CharField(max_length=50)
    email = models.EmailField(unique=True)
    age = models.PositiveIntegerField(validators=[MinValueValidator(1), MaxValueValidator(140)])
    password = models.CharField(max_length=12)

    def __str__(self):
        return self.username


class Comments(models.Model):
    user = models.ForeignKey(ProfileUser, on_delete=models.CASCADE, related_name='comments')
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='comment')
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    parent = models.ForeignKey('self', null=True, blank=True, related_name='replies', on_delete=models.CASCADE)
    receiever = models.ForeignKey(ProfileUser,related_query_name='recieved_comments', null=True, blank=True,
                                 on_delete=models.CASCADE)

    # def __str__(self):
    #     return f"coment by {self.user.username}"
    def is_reply(self):
        return self.parent is not None

    def __str__(self):
        if self.is_reply():
            return f'{self.user} --> {self.receiever} ریبلای'
        return f'{self.user} کامنت اصلی'


# in baakhs bayad to forms.py bashe badan tamrenesh kon
class GameScore(models.Model):
    user = models.ForeignKey(ProfileUser, on_delete=models.CASCADE)
    game = models.ForeignKey(Game, on_delete=models.CASCADE, related_name='scores')
    score = models.PositiveSmallIntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        unique_together = ('user', 'game')
