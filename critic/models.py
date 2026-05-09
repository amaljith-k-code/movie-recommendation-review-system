from django.db import models
from django.contrib.auth.models import User


class CustomUser(models.Model):
    user = models.OneToOneField(
        User,
        on_delete=models.CASCADE,
        related_name='extras'
    )
    profile_pic = models.ImageField(
        upload_to='profile_pics',
        blank=True,
        null=True,
        default='profile_pics/default.png'
    )

    def __str__(self):
        return self.user.username


class Cinema(models.Model):
    GENRE_CHOICES = [
        ('Action', 'Action'),
        ('Adventure', 'Adventure'),
        ('Comedy', 'Comedy'),
        ('Drama', 'Drama'),
        ('Fantasy', 'Fantasy'),
        ('Historical', 'Historical'),
        ('Horror', 'Horror'),
        ('Mystery', 'Mystery'),
    ]

    tmdb_id = models.IntegerField(blank=True, null=True)
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    name = models.CharField(max_length=250)
    description = models.TextField()
    year = models.IntegerField()
    review = models.TextField(default="No review yet")
    img = models.ImageField(upload_to='web')
    genre = models.CharField(max_length=250, choices=GENRE_CHOICES)

    poster_url = models.URLField(max_length=500, blank=True, null=True)
    trailer_link = models.URLField(max_length=500, blank=True, null=True)
    trailer_thumbnail = models.ImageField(
        upload_to='trailer_thumbnails/',
        blank=True,
        null=True
    )
    trailer_thumbnail_url = models.URLField(max_length=500, blank=True, null=True)

    def __str__(self):
        return self.name


# Old simple movie comment model
# Keep this for now. Don't delete it yet.
class Comment(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    cinema = models.ForeignKey(Cinema, on_delete=models.CASCADE)
    comment = models.TextField()
    created_on = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} commented on {self.cinema.name}"


# New main review model
class Review(models.Model):
    cinema = models.ForeignKey(
        Cinema,
        on_delete=models.CASCADE,
        related_name="reviews"
    )
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )
    title = models.CharField(max_length=200)
    review_text = models.TextField()
    rating = models.IntegerField(default=5)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} reviewed {self.cinema.name}"


# Comments under a review
class ReviewComment(models.Model):
    review = models.ForeignKey(
        Review,
        on_delete=models.CASCADE,
        related_name="comments"
    )
    user = models.ForeignKey(
        'auth.User',
        on_delete=models.CASCADE
    )
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} commented on review {self.review.id}"