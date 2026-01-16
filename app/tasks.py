from celery_app import celery_app
from asgiref.sync import async_to_sync
import aiohttp

async def fetch_url(url, ticket):
	payload = {
		'jsonrpc': '2.0',
		'id': 4497,
		'method': 'public/get_last_settlements_by_currency',
		'params': {
			'currency': ticket,
			'type': 'delivery',
			'count': 2
		}
	}
	async with aiohttp.ClientSession() as session:
		async with session.get(url, json=payload) as response:
			# if response.status == 200:
				# print('response -----', await response.json(content_type=None))
			response_json = await response.text()
			print('json -----', response_json)
			# return response_json



@celery_app.task(name='tasks.get_cryptos_current_price')
def get_cryptos_current_price(url):
	btc_response_json = async_to_sync(fetch_url)(url, 'BTC')
	# eth_response_json = async_to_sync(fetch_url)(url, 'ETH')
