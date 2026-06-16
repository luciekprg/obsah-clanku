# Obsah Webu - Claude.md

## Projekt
Systém pro klasifikaci a sumarizaci článků ze Seznam Zpráv a dalších zdrojů.

## Struktura projektu

```
obsah-webu/
├── klasifikace/
│   ├── ekonomika/           # Články o ekonomice a firmách
│   ├── politika/            # Články o politice
│   ├── sport/               # Články o sportu
│   ├── krimi/               # Články o kriminalitě
│   └── ostatní/             # Ostatní kategorie
├── zdroj/                   # Zdrojové soubory
├── clanek_klasifikator.html # HTML rozhraní
├── fetch_article.py         # Python script pro stahování
└── README.md
```

## Workflow - Klasifikace a sumarizace článků

### Proces
1. **Stažení obsahu** - WebFetch tool stáhne obsah z URL
2. **Analýza** - Determine main topic/category from content
3. **Klasifikace** - Přiřaď článek do jedné z kategorií (ekonomika, politika, sport, krimi, ostatní)
4. **Sumarizace** - Vytvoř strukturovanou sumarizaci max 500 znaků
5. **Uložení** - Vytvoř soubor ve správné podložce

### Formát sumarizačního souboru

```
KLASIFIKACE: [Kategorie]/[Podkategorie]
DATUM: YYYY-MM-DD
ZDROJ: [Název zdroje]
URL: [Odkaz na článek]

KLÍČOVÁ SLOVA: [seznam oddělený čárkami]

=== SUMARIZACE ===
[Stručný souhrn článku, max 500 znaků]

=== ANALÝZA ===
[Hlubší analýza a kontext, 2-3 odstavce]
```

### Jmenování souborů
Format: `YYYY-MM-DD_[název-tématu].txt`
Příklad: `2026-06-16_SpaceX-burza-dominance.txt`

## Skill `obsah-clanku`
- **Co dělá:** Klasifikuje a sumarizuje články do složek
- **Jak se volá:** `/obsah-clanku [URL]`
- **Výstup:** Vytvoří `.txt` soubor v `klasifikace/[kategorie]/`

### Požadavky
- Skill musí VŽDY stáhnout skutečný obsah článku (WebFetch tool)
- Nesmí se spoléhat na URL slug k určení tématu
- Musí obsahovat úplnou sumarizaci, nikoli jen stub

## Příklad - SpaceX článek (2026-06-16)

**Zdroj:** Seznam Zprávy  
**Téma:** SpaceX IPO na Nasdaq  
**Kategorie:** Ekonomika/Firmy  
**Obsah:**
- SpaceX vstoupila na burzu s valuací ~2 biliony USD
- Falcon 9 realizuje 75% všech orbitálních startů
- Starlink (10,500+ satelitů) je klíčová výhoda
- Sebepodporující cyklus: starty financují síť, síť generuje příjmy
- Konkurence zaostává (Blue Origin, ULA, Čína)
- Riziko: závislost na úspěchu Starship a kontinuálním Starlinku

**Soubor:** `klasifikace/ekonomika/2026-06-16_SpaceX-burza-dominance.txt`

## Poznámky pro budoucí práci

- Pokaždé použít WebFetch k stažení skutečného obsahu
- Ověřit kategorii z obsahu, ne z URL
- Sumarizace musí být věcná a informativní
- Klíčová slova extrahovat z textu (témata, osoby, názvy firem)
- Soubory jsou immutable - nepředepisují se, vytvářejí se nové
