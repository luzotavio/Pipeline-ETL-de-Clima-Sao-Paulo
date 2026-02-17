import requests
import json
from pathlib import Path
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

def extract_weather_data(url:str):
    response = requests.get(url)
    
    if response.status_code != 200:
        logging.error(f'Erro na requisição: Status {response.status_code}')
        return None  # Retorna None para indicar falha crítica
    
    data = response.json()
    
    # Garantindo que o caminho seja sempre dentro de src/data/
    output_path = Path(__file__).parent / 'data' / 'weather_data.json'
    output_path.parent.mkdir(parents=True, exist_ok=True)
    
    with open(output_path, 'w') as f:
        json.dump(data, f, indent=4)
        
    logging.info(f'Arquivo salvo em {output_path}')
    return data
