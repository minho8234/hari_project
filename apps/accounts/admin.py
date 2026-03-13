from django.contrib import admin
from .models import User, Subscription, PaymentHistory
admin.site.register(User)
admin.site.register(Subscription)
admin.site.register(PaymentHistory)
