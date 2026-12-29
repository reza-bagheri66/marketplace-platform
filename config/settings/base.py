"""Settings shared by the development and production environments."""

import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parents[2]

SECRET_KEY = os.environ.get("DJANGO_SECRET_KEY", "")
DEBUG = False
ALLOWED_HOSTS = []

INSTALLED_APPS = [
    "django.contrib.admin",
    "django.contrib.auth",
    "django.contrib.contenttypes",
    "django.contrib.sessions",
    "django.contrib.messages",
    "django.contrib.staticfiles",
    "apps.accounts.apps.AccountsConfig",
    "apps.advertising.apps.AdvertisingConfig",
    "apps.audit.apps.AuditConfig",
    "apps.b2b.apps.B2bConfig",
    "apps.cart.apps.CartConfig",
    "apps.catalog.apps.CatalogConfig",
    "apps.commerce.apps.CommerceConfig",
    "apps.common.apps.CommonConfig",
    "apps.geo.apps.GeoConfig",
    "apps.inventory.apps.InventoryConfig",
    "apps.logistics.apps.LogisticsConfig",
    "apps.measurement.apps.MeasurementConfig",
    "apps.media_assets.apps.MediaAssetsConfig",
    "apps.notifications.apps.NotificationsConfig",
    "apps.orders.apps.OrdersConfig",
    "apps.organizations.apps.OrganizationsConfig",
    "apps.payments.apps.PaymentsConfig",
    "apps.platform_accounting.apps.PlatformAccountingConfig",
    "apps.platform_promotions.apps.PlatformPromotionsConfig",
    "apps.pos.apps.PosConfig",
    "apps.pricing.apps.PricingConfig",
    "apps.returns.apps.ReturnsConfig",
    "apps.reviews.apps.ReviewsConfig",
    "apps.search.apps.SearchConfig",
    "apps.settlements.apps.SettlementsConfig",
    "apps.store_promotion.apps.StorePromotionConfig",
    "apps.stores.apps.StoresConfig",
    "apps.support.apps.SupportConfig",
    "apps.verification.apps.VerificationConfig",
]

MIDDLEWARE = [
    "django.middleware.security.SecurityMiddleware",
    "django.contrib.sessions.middleware.SessionMiddleware",
    "django.middleware.common.CommonMiddleware",
    "django.middleware.csrf.CsrfViewMiddleware",
    "django.contrib.auth.middleware.AuthenticationMiddleware",
    "django.contrib.messages.middleware.MessageMiddleware",
    "django.middleware.clickjacking.XFrameOptionsMiddleware",
]

ROOT_URLCONF = "config.urls"

TEMPLATES = [
    {
        "BACKEND": "django.template.backends.django.DjangoTemplates",
        "DIRS": [],
        "APP_DIRS": True,
        "OPTIONS": {
            "context_processors": [
                "django.template.context_processors.request",
                "django.contrib.auth.context_processors.auth",
                "django.contrib.messages.context_processors.messages",
            ],
        },
    },
]

WSGI_APPLICATION = "config.wsgi.application"
ASGI_APPLICATION = "config.asgi.application"

DATABASES = {
    "default": {
        "ENGINE": "django.db.backends.postgresql",
        "NAME": os.environ.get("POSTGRES_DB", ""),
        "USER": os.environ.get("POSTGRES_USER", ""),
        "PASSWORD": os.environ.get("POSTGRES_PASSWORD", ""),
        "HOST": os.environ.get("POSTGRES_HOST", "127.0.0.1"),
        "PORT": os.environ.get("POSTGRES_PORT", "5434"),
    }
}

STATIC_URL = "static/"
