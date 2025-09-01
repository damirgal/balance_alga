import requests
import re
import time
import json


def handler():
    with open('env.json', 'r', encoding='utf-8') as file:
        cross = json.load(file)

    card_list = cross['card_list']
    url = 'https://pay.brsc.ru/Alga.pay/GoldenCrownSite.php'

    res = []
    for k, v in card_list.items():
        data = {'cardnumber': v}
        response = requests.post(url, data=data)
        time.sleep(0.3)
        balance = re.search(r'<p>(\d+) руб\.<\/p>', response.text)
        if balance:
            balance = balance.group(1)
            s = f'{k} ({v}): {balance} руб.'
            if int(balance) < cross['min_balance']:
                res.append(s)

    if len(res) > 0:
        text = 'Баланс карты Алга:\n' + '\n'.join(res)
        api_token = cross['api_token']
        requests.get(
            'https://api.telegram.org/bot'+api_token+'/sendMessage'.format(api_token),
            params=dict(
                chat_id=cross['chat_id'],
                text=text
            ))

    return {
            'statusCode': 200,
        }


handler()

