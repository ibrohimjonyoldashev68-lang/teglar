from django.db import models

class Teg(models.Model):
    ism = models.CharField(max_length=200)
    qayerdan = models.CharField(max_length=200)
    created = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.ism
