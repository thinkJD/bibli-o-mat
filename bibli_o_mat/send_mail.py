import requests


class SendNotification():
    def __init__(self, ntfy_url: str) -> None:
        self.ntfy_url = ntfy_url

    def send_notification(
            self,
            user_name: str,
            mediums: list,
            account_info: dict):
        message = self.render_message(mediums, account_info)
        response = requests.post(
            self.ntfy_url,
            data=message.encode('utf-8'),
            headers={
                'Title': f'bibli-o-mat hat Geld gespart ({user_name})',
                'Tags': 'books,robot',
            },
            timeout=30,
        )
        response.raise_for_status()
        print('Notification sent for', user_name)

    def render_message(self, mediums: list, account_info: dict):
        table = ""
        for medium in mediums:
            table += f"📅 {medium['deadline']} 📗 {medium['title']}\n"
            table += f"  Author: {medium['author']}\n"
            table += f"  Format: {medium['format']}\n\n"

        cost_saved = len(mediums) * 2

        return f"""Beep Boop 🤖

Ich war fleißig, dass Du es nicht sein musst.
Mit Freude habe ich folgende Medien verlängert:

{table}Du musst nicht zur Bibliothek und musst keine
{cost_saved}€ Säumnisgebühr zahlen 🤑.

Hier noch einige infos zu deinem Konto:
Karte gültig bis: {account_info['card_valid']}
Angefallene Kosten: {account_info['fees']}

bibli-o-mat over and out 🚀
"""
