from django.contrib import admin
from .models import Teacher , Notice , ContactMessage

admin.site.register(Teacher),
admin.site.register(Notice),
admin.site.register(ContactMessage)