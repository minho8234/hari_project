from django.db import models
from django.conf import settings

class ShopItem(models.Model):
    name = models.CharField(max_length=100)
    description = models.TextField()
    image = models.ImageField(upload_to='shop/', null=True, blank=True)
    emoji = models.CharField(max_length=10, default='🎁')
    points_cost = models.IntegerField()
    stock = models.IntegerField(default=-1)  # -1 = unlimited
    is_limited = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        verbose_name = '굿즈상점'

class Purchase(models.Model):
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE)
    item = models.ForeignKey(ShopItem, on_delete=models.CASCADE)
    purchased_at = models.DateTimeField(auto_now_add=True)
    points_used = models.IntegerField()

    class Meta:
        verbose_name = '구매내역'
