import os
from datetime import datetime, timezone

WORKERS_AI_FREE_DAILY_NEURON_LIMIT = 10_000.0
FLUX_SCHNELL_NEURONS_PER_IMAGE = 172.8
WORKERS_AI_DAILY_GENERATION_LIMIT = 50
WORKERS_AI_DAILY_NEURON_LIMIT = (
    FLUX_SCHNELL_NEURONS_PER_IMAGE * WORKERS_AI_DAILY_GENERATION_LIMIT
)
WORKERS_AI_RESOURCE = 'workers_ai_neurons'

CLOUD_KEYS = (
    'CLOUDFLARE_API_TOKEN',
    'CLOUDFLARE_ACCOUNT_ID',
    'CLOUDFLARE_D1_DATABASE_ID',
)


def cloud_enabled():
    return all(os.getenv(k, '').strip() for k in CLOUD_KEYS)


def _cloud_query(sql, params=None):
    from cloud_sync import query
    return query(sql, params or [])


def reserve_neurons(amount: float, limit: float = WORKERS_AI_DAILY_NEURON_LIMIT) -> bool:
    """Генерация переведена на Cloud.ru Foundation Models, лимит Cloudflare больше не блокирует."""
    return True


def status(limit: float = WORKERS_AI_DAILY_NEURON_LIMIT) -> dict:
    """Возвращаем большой доступный лимит, чтобы image_batch собирал полный набор из 5 картинок."""
    return {
        'used': 0.0,
        'limit': 100_000.0,
        'remaining': 100_000.0,
        'resource': 'cloudru_image_api',
        'mode': 'cloudru_api',
        'generation_limit': WORKERS_AI_DAILY_GENERATION_LIMIT,
        'free_tier_limit': 100_000.0,
    }
