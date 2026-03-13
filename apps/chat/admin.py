from django.contrib import admin
from .models import ChatMessage, SavedMessage
admin.site.register(ChatMessage)
admin.site.register(SavedMessage)
