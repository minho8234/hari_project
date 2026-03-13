# apps/feed/models.py
from django.db import models
from django.conf import settings

class FeedPost(models.Model):
    TAGS = [('패션','패션'),('일상','일상'),('테크','테크'),('여행','여행'),('뷰티','뷰티'),('음악','음악'),('맛집','맛집'),('운동','운동')]
    title = models.CharField(max_length=200)
    caption = models.TextField()
    image = models.ImageField(upload_to='feed/', null=True, blank=True)
    emoji = models.CharField(max_length=10, default='✨')
    tag = models.CharField(max_length=20, choices=TAGS, default='일상')
    likes = models.ManyToManyField(settings.AUTH_USER_MODEL, blank=True, related_name='liked_posts')
    created_at = models.DateTimeField(auto_now_add=True)
    is_published = models.BooleanField(default=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = '피드'

    def like_count(self):
        return self.likes.count()


class FeedComment(models.Model):
    post = models.ForeignKey(FeedPost, on_delete=models.CASCADE, related_name='comments')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['created_at']
