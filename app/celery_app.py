from celery import Celery
from datetime import timedelta
import aiohttp

CELERY_BROKER_URL = 'redis://redis:6379/0'
CELERY_RESULT_BACKEND = 'redis://redis:6379/1'

celery_app = Celery(
    "fastapi_celery_app",
    broker=CELERY_BROKER_URL,
    backend=CELERY_RESULT_BACKEND,
    include=["tasks"]
)

# celery_app.conf.update(
#     result_backend=CELERY_RESULT_BACKEND,
#     broker_url='amqp://guest:guest@rabbitmq:5672//'
# )

# @celery_app.task(name='tasks.get_cryptos_current_price')
# async def get_cryptos_current_price(url):
#     payload = {
#         'jsonrpc': '2.0',
#         'id': 4497,
#         'method': 'public/get_last_settlements_by_currency',
#         'params': {
#             'currency': 'BTC',
#             'type': 'delivery',
#             'count': 2
#         }
#     }
#     async with aiohttp.ClientSession() as session:
#         async with session.get(url, json=payload) as response:
#             print(response)
#             response_json = await response.json()
#             print(response_json)


# Optional configuration for periodic tasks
celery_app.conf.beat_schedule = {
    'run-this-task-every-minute': {
        'task': 'tasks.get_cryptos_current_price',
        'schedule': timedelta(seconds=60), # seconds
        'args': ('https://derbit.com/api/v2/public/get_last_settlements_by_currency',)
    },
}

celery_app.conf.timezone = 'UTC'
