from django.db import models
from django.contrib.auth.models import User
# Create your models here.


class Profile(models.Model):
    user=models.OneToOneField(User,on_delete=models.CASCADE,null=True,related_name='profile')
    image=models.ImageField(upload_to='profile-image/',blank=True,null=True,default='/images/profile.png')
    bio=models.TextField(blank=True,null=True)

    def __str__(self):
        return self.user.get_full_name()