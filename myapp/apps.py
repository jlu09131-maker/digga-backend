import os
from django.apps import AppConfig
from django.db.utils import OperationalError, ProgrammingError
from django.contrib.auth import get_user_model
import logging

logger = logging.getLogger(__name__)

class MyappConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'myapp'

    def ready(self):
        # Skip if running migrations or in a management command that doesn't need this
        if os.environ.get('RUN_MAIN') == 'true' or 'gunicorn' in os.environ.get('SERVER_SOFTWARE', ''):
            try:
                self._create_admin_user()
            except Exception as e:
                logger.warning(f"Could not create admin user: {e}")

    def _create_admin_user(self):
        Person = get_user_model()
        
        try:
            from django.db import connection
            table_name = Person._meta.db_table
            if table_name not in connection.introspection.table_names():
                logger.info("Table not ready, skipping admin creation.")
                return

            email = "kishantripathi9203@gmail.com"
            password = os.environ.get("ADMIN_PASSWORD", "ussh4fm7cr")
            name = "Kishan Tripathi"
            mobile = "8305671558"
            role = "Admin"

            if not Person.objects.filter(email=email).exists():
                Person.objects.create_superuser(
                    email=email,
                    password=password,
                    name=name,
                    mobile=mobile,
                    role=role
                )
                logger.info(f"✅ Admin user {email} created.")
            else:
                logger.info(f"Admin user {email} already exists.")

        except (OperationalError, ProgrammingError) as e:
            logger.debug(f"Database not ready yet: {e}")