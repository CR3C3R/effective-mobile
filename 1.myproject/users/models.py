from django.contrib.auth.models import AbstractUser

class CustomUser(AbstractUser):
    """Пользователь без middle_name"""
    def soft_delete(self):
        self.is_active = False
        self.save()
