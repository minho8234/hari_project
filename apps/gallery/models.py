# apps/gallery/models.py
from django.db import models

class GalleryItem(models.Model):
    TYPE_CHOICES = [('photo','사진'),('video','영상')]
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    image = models.ImageField(upload_to='gallery/', null=True, blank=True)
    youtube_url = models.URLField(blank=True)
    item_type = models.CharField(max_length=10, choices=TYPE_CHOICES, default='photo')
    is_premium = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        verbose_name = '갤러리'
