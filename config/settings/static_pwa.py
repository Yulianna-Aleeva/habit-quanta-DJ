def get_static_and_media(base_dir):
    return {
        'STATIC_URL': 'static/',
        'STATICFILES_DIRS': [base_dir / 'static'],
        'STATIC_ROOT': base_dir / 'staticfiles',
        'MEDIA_URL': 'media/',
        'MEDIA_ROOT': base_dir / 'media',
    }
