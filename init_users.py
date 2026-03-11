import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
django.setup()

from django.contrib.auth.models import User

def init():
    # Create Admin
    if not User.objects.filter(username='admin').exists():
        User.objects.create_superuser('admin', 'admin@example.com', 'adminpass123')
        print("Admin user created (admin / adminpass123)")
    else:
        print("Admin user already exists")

    # Create Normal User
    if not User.objects.filter(username='user').exists():
        User.objects.create_user('user', 'user@example.com', 'userpass123')
        print("Normal user created (user / userpass123)")
    else:
        print("Normal user already exists")

if __name__ == '__main__':
    init()
