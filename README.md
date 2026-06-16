# 📰 Klasifikátor a Sumarizátor Zpravodajských Články

Automatická aplikace pro klasifikaci a sumarizaci články z libovolného URL.

```
URL → Analýza → Klasifikace → Sumarizace → Soubor v kategorii
```

---

## ✨ Features

- 🤖 **Automatická klasifikace** do 5 kategorií
- 📝 **Inteligentní sumarizace** (max. 500 znaků)
- 🌐 **Web i Desktop** – webová aplikace nebo Python skript
- 💾 **Organizované ukládání** do složek podle tématu
- ⚡ **Okamžité zpracování** pomocí Claude API
- 🇨🇿 **Čeština** – sumarizace v češtině

---

## 📦 Co je součástí

### 1. Webová aplikace
- **Soubor:** `clanek_klasifikator.html`
- **Popis:** Spustitelná v jakémkoliv prohlížeči
- **Výhody:** Bez instalace, jednoduché rozhraní

### 2. Python skript
- **Soubor:** `clanek_klasifikator.py`
- **Popis:** Plnohodnotný příkazový řádek
- **Výhody:** Automatizace, batch processing

### 3. Konfigurace
- **requirements.txt** – Python dependencies
- **config.py** – Nastavení aplikace
- **install.sh** – Instalační skript (Linux/Mac)

### 4. Dokumentace
- **NAVOD.md** – Detailný návod
- **PRIKLAD_VYSLEDEK.txt** – Příklad výstupu
- **README.md** – Tento soubor

---

## 🚀 Rychlý start

### Varianta 1: Webová aplikace (nejjednoduší)
1. Otevři `clanek_klasifikator.html` v prohlížeči
2. Vlož URL článku
3. Klikni "Analyzovat"
4. Stáhni výsledek

### Varianta 2: Python skript
```bash
# Instalace
pip install -r requirements.txt
export ANTHROPIC_API_KEY="sk-ant-..."

# Spuštění
python3 clanek_klasifikator.py "https://example.com/clanek"
```

---

## 📊 Kategorie

| Ikona | Kategorie | Příklad |
|-------|-----------|---------|
| 📊 | **Ekonomika** | Burzy, bankovnictví, hospodářství |
| 🏛️ | **Politika** | Volby, parlament, vláda |
| ⚠️ | **Krimi** | Trestné činy, nehody, bezpečnost |
| ⚽ | **Sport** | Fotbal, hokej, olympiáda |
| 📄 | **Ostatní** | Věda, kultura, ostatní témata |

---

## 📁 Výstupní struktura

```
sumarizace/
├── ekonomika/
│   ├── 2025-01-15_stock_market_analysis.txt
│   └── 2025-01-16_central_bank_decision.txt
├── politika/
│   └── 2025-01-15_parliamentary_vote.txt
├── krimi/
│   ├── 2025-01-14_bank_robbery.txt
│   └── 2025-01-15_traffic_accident.txt
├── sport/
│   └── 2025-01-15_national_league.txt
└── ostatni/
    └── 2025-01-15_space_discovery.txt
```

---

## 📋 Formát souboru

```
=== SUMARIZACE ČLÁNKU ===

Kategorie: EKONOMIKA
Datum sumarizace: 2025-01-15
Název: Česká ekonomika zrychlila růst
Zdroj: https://example.com/clanek

========================================

[Sumarizace max. 500 znaků v češtině]
```

---

## 🔧 Konfigurace

Všechna nastavení jsou v `config.py`:

```python
MODEL = "claude-sonnet-4-6"
MAX_SUMMARY_LENGTH = 500
OUTPUT_DIR = "sumarizace"
CATEGORIES = ["ekonomika", "politika", "krimi", "sport", "ostatni"]
```

---

## 🔑 API klíč

Aplikace vyžaduje klíč od Anthropic:

1. Jdi na https://console.anthropic.com
2. Vytvoř nový API klíč
3. Nastav proměnnou:
   ```bash
   export ANTHROPIC_API_KEY="sk-ant-..."
   ```

---

## ⚡ Příklady použití

### Web – Jednoduchý článek
```
Input:  https://www.novinky.cz/clanek
Output: 2025-01-15_nazev_clanku.txt
        Kategorie: OSTATNÍ
        Sumarizace: [text]
```

### Python – Dávkové zpracování
```bash
python3 clanek_klasifikator.py "https://clanek1.com"
python3 clanek_klasifikator.py "https://clanek2.com"
python3 clanek_klasifikator.py "https://clanek3.com"
```

### Python – Interaktivní
```bash
python3 clanek_klasifikator.py
# Pak zadávej URL po jednom
```

---

## 🛠️ Pokročilé

### Vlastní kategorie
V `config.py` změň:
```python
CATEGORIES = ["tvoje_kategorie_1", "tvoje_kategorie_2"]
```

### Vlastní formát výstupu
Uprav v `config.py`:
```python
OUTPUT_FILE_HEADER = """..."""
```

### Import do vlastního kódu
```python
from clanek_klasifikator import classify_and_summarize, extract_article_from_url

article = extract_article_from_url("https://...")
result = classify_and_summarize(article)
```

---

## 🐛 Troubleshooting

| Problém | Řešení |
|---------|--------|
| API klíč nenalezen | `export ANTHROPIC_API_KEY="..."`  |
| Chyba při stahování | Ověř si URL a síť |
| Nefunguje klasifikace | Zkus jiný článek |
| Soubor se neuloží | Zkontroluj práva k zápisu |

---

## 📞 Podpora

- 📖 Detailné návody najdeš v `NAVOD.md`
- 🔍 Příklad výstupu je v `PRIKLAD_VYSLEDEK.txt`
- 💬 Zkus jinou URL nebo článek

---

## 📄 Licenční informace

Vytvořeno pro osobní a komerční použití s Claude API.

---

## 🎯 Budoucí plány

- [ ] GUI desktop aplikace (PyQt/Tkinter)
- [ ] Podpora více jazyků
- [ ] Export do PDF/DOCX
- [ ] Zpracování e-mailů
- [ ] Cloud synchronizace

---

**Verze:** 1.0  
**Datum vytvoření:** 2025-01-15  
**Poslední aktualizace:** 2025-01-15  
**Stav:** ✅ Funkční
