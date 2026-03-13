from django.contrib import admin
from .models import FeedPost, FeedComment
admin.site.register(FeedPost)
admin.site.register(FeedComment)
