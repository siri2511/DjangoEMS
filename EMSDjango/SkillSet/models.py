from django.db import models

class Skills(models.Model):
    emailid = models.CharField(max_length=250)
    skills = models.TextField()
