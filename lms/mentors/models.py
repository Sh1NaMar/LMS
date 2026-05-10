from django.db import models

class Mentor(models.Model):
    first_name = models.CharField(max_length=100)
    last_name = models.CharField(max_length=100)
    phone_number = models.IntegerField()
    avatar = models.ImageField(upload_to='mentor_avatar')

