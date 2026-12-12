import os


def get_databases(base_dir):
    postgres_db = os.getenv('POSTGRES_DB', '').strip()
    if postgres_db:
        return {
            'default': {
                'ENGINE': 'django.db.backends.postgresql',
                'NAME': postgres_db,
                'USER': os.getenv('POSTGRES_USER', 'postgres'),
                'PASSWORD': os.getenv('POSTGRES_PASSWORD', ''),
                'HOST': os.getenv('POSTGRES_HOST', '127.0.0.1'),
                'PORT': os.getenv('POSTGRES_PORT', '5432'),
            }
        }
    return {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': base_dir / 'db.sqlite3',
        }
    }
