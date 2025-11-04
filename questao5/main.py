from bs4 import BeautifulSoup
import requests

with open('jogadas.html', 'r', encoding='utf-8') as file:
    content = file.read()
    soup = BeautifulSoup(content, 'html.parser')

table = soup.find('table', {'id': 'plays'})
rows = table.find_all('tr')

count_wins_player1 = 0

for row in rows:
    tds = row.find_all('td')
    for i in range(0, len(tds), 2):
        if tds[i].get_text().strip() == "pedra":
            if tds[i + 1].get_text().strip() == "tesoura":
                count_wins_player1 += 1
        elif tds[i].get_text().strip() == "tesoura":
            if tds[i + 1].get_text().strip() == "papel":
                count_wins_player1 += 1
        elif tds[i].get_text().strip() == "papel":
            if tds[i + 1].get_text().strip() == "pedra":
                count_wins_player1 += 1
print("Número de vitórias do jogador 1 é: ", count_wins_player1)