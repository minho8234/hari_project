from django.db import models

class Schedule(models.Model):
    TYPE_CHOICES = [('live','라이브'),('event','이벤트'),('release','컨텐츠 공개'),('personal','개인일정')]
    title = models.CharField(max_length=200)
    description = models.TextField(blank=True)
    schedule_type = models.CharField(max_length=20, choices=TYPE_CHOICES, default='event')
    start_date = models.DateField()
    start_time = models.TimeField(null=True, blank=True)
    is_highlight = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['start_date', 'start_time']
        verbose_name = '스케줄'
