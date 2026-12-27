from django.dispatch import receiver
from django.db.models.signals import post_save
from .models import User, Profile



@receiver(post_save, sender=User)
def CreateProfile(sender, instance, created, **kwargs):
    if created:
        Profile.objects.create(user = instance)

        print(f'created profile for {instance.username}')