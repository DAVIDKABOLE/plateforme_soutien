from django.db import models
from django.contrib.auth.models import User
class Document(models.Model):
    titre=models.CharField(max_length=255)
    fichier=models.FileField(upload_to='documents/')
    utilisateur=models.ForeignKey(User,on_delete=models.CASCADE)
    date=models.DateTimeField(auto_now_add=True)

def __str__(self):
    return "voici le titre du livre :{self.titre}"


