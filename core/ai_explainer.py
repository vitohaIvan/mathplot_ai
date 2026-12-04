import os

from dotenv import load_dotenv
from openai import OpenAI


def explain_analysis(formula: str, report_json: str) -> str:
    load_dotenv()
    api_key = os.getenv('NVIDIA_API_KEY')
    if not api_key:
        raise RuntimeError('Добавь NVIDIA_API_KEY в файл .env')
    
    client = OpenAI(
        base_url='https://integrate.api.nvidia.com/v1',
        api_key=api_key,
        timeout=30.0,
    )
    response = client.chat.completions.create(
        model='nvidia/nemotron-3.5-lightning-30b-a3b',
        messages=[
            {
                'role': 'system',
                'content': (
                    'Ты объясняешь результаты исследования функции студенту. '
                    'Пиши по-русски и опирайся на переданный отчёт. '
                    'Разбери область определения, асимптоты и поведение графика. '
                    'Если в отчёте чего-то нет, укажи это.'
                ),
            },
            {
                'role': 'user',
                'content': f'Функция: {formula}\n\nОтчёт SymPy:\n{report_json}',
            },
        ],
        max_tokens=1000,
        extra_body={'chat_template_kwargs': {'enable_thinking': False}},
    )
    explanation = response.choices[0].message.content
    if not explanation:
        raise RuntimeError('NVIDIA вернула пустое объяснение')