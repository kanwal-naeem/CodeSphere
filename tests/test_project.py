def test_django_settings_loaded(settings):
    assert "backend.accounts" in settings.INSTALLED_APPS
    assert "backend.problems" in settings.INSTALLED_APPS
    assert "backend.submissions" in settings.INSTALLED_APPS