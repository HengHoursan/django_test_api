from django.db import models

class Guest(models.Model):
    class Meta:
        db_table = 'guest'
    full_name = models.CharField(max_length=200)
    contact = models.CharField(max_length=100, unique=True) # Can be email or phone
    country = models.CharField(max_length=100)

    def __str__(self):
        return self.full_name