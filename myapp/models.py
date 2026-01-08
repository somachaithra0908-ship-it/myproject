from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    phone_number= models.IntegerField(default=0)
    percentage = models.FloatField()
    image = models.ImageField(upload_to='student_images/', null=True, blank=True)
