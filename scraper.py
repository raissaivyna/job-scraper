import requests
import csv
from bs4 import BeautifulSoup

URL = "https://realpython.github.io/fake-jobs/"


def fetch_page(url):
    try:
        response = requests.get(url, timeout=10)
        response.raise_for_status()
        return response.text
    except requests.exceptions.RequestException as e:
        print(f"Erro ao buscar a página: {e}")
        return None


def parse_page(html):
    soup = BeautifulSoup(html, "html.parser")
    cards = soup.find_all("div", class_="card")
    print(f"Vagas encontradas: {len(cards)}")
    return cards


def extract_jobs(cards):
    jobs = []
    for card in cards:
        title = card.find("h2")
        company = card.find("h3")
        location = card.find("p")
        links = card.find_all("a", class_="card-footer-item")
        link = links[-1] if links else None

        job = {
            "title": title.text.strip() if title else "N/A",
            "company": company.text.strip() if company else "N/A",
            "location": location.text.strip() if location else "N/A",
            "url": link["href"] if link else "N/A",
        }
        jobs.append(job)
    return jobs


def save_csv(jobs, filename="jobs.csv"):
    with open(filename, "w", newline="", encoding="utf-8") as f:
        fieldnames = ["title", "company", "location", "url"]
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(jobs)
    print(f"Salvo em {filename} com {len(jobs)} vagas")


if __name__ == "__main__":
    html = fetch_page(URL)
    if html:
        cards = parse_page(html)
        jobs = extract_jobs(cards)
        save_csv(jobs)
