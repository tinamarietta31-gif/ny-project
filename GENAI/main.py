from fastapi import FastAPI
from app.models.models import Item
from app.services.services import calculate_total_price

app = FastAPI()

@app.get('/')
def read_root():
    return {'message': 'Welcome to the GENAI API'}

@app.post('/items/')
def process_item(item: Item):
    total_price = calculate_total_price(item)
    return {
        'item_name': item.name,
        'total_price_with_tax': total_price,
        'message': 'Item processed successfully.'
    }