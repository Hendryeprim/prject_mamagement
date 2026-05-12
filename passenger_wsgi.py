<<<<<<< HEAD
import os
import sys

# Project root path (cPanel full path கொடுக்கணும்)
sys.path.insert(0, '/home/prasowla/project.prasowlabs.in')

# Django settings path
os.environ['DJANGO_SETTINGS_MODULE'] = 'projectmanager.settings'

from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
=======
import sys
import os

# Project root path
sys.path.insert(0, '/opt/render/project/src')  

# Django settings
os.environ['DJANGO_SETTINGS_MODULE'] = 'settings' 

# WSGI application
from django.core.wsgi import get_wsgi_application
application = get_wsgi_application()
>>>>>>> 8167baef205523defe709f44fa8bbba86bfeada3
