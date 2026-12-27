# Fjord – Apple TV Experience for Kodi

**Polska skórka Kodi 21 inspirowana tvOS / Apple TV 4K.**

![Ekran główny](docs/screenshots/home.jpg)

## Funkcje

- Nowoczesny ekran główny w stylu tvOS
- Centrum filmów i seriali
- Rekomendacje i kontynuowanie oglądania
- Integracja YouTube i TVP VOD
- Telewizja na żywo, sport i treści dla dzieci
- Centrum sterowania
- Przeprojektowane ustawienia
- Polska wersja interfejsu

## TV na żywo

- **Web TV** otwiera 16 stacji z [listy M3U](skin.x3no.fjord/playlists/WebTV.m3u). Naciśnij OK na wybranym kanale. Wstecz prowadzi do wyboru źródła. Nie trzeba instalować klienta IPTV.
- **Moje kanały** pokazuje stacje z PVR, gdy Kodi je udostępnia. Godziny, postęp i kolejna audycja pochodzą z EPG dostawcy. Web TV nie zawiera osobnego przewodnika.
- **Kanały TVP** i archiwum wymagają włączonej wtyczki TVP VOD.

Lista zawiera wybrane adresy HTTPS z [IPTV-org](https://github.com/iptv-org/iptv/blob/master/streams/pl.m3u). Skórka łączy się z serwerem nadawcy lub jego CDN dopiero po wyborze kanału. Adresy, ramówki i dostępność regionalna mogą się zmienić. Skórka nie modyfikuje innych list IPTV.

Po zmianie listy przebuduj okno poleceniem `python3 scripts/build_webtv.py` (Python 3.9 lub nowszy). Zatwierdź razem plik M3U i wygenerowany XML.

## Zrzuty ekranu

![TV](docs/screenshots/tv.jpg)
![Ustawienia](docs/screenshots/settings.jpg)
![Aktualizacje](docs/screenshots/updates.jpg)
![Programy](docs/screenshots/program.jpg)

## Instalacja

1. Pobierz najnowszy plik ZIP z [Releases](https://github.com/x3no-eu/Fjord/releases).
2. W Kodi: **Dodatki → Zainstaluj z pliku ZIP → Fjord**.
3. Aktywuj skórkę w **Ustawienia → Interfejs → Skórka**.

### Automatyczne aktualizacje

Dodaj repozytorium X3nO w Kodi (**Dodatki → Zainstaluj z pliku ZIP** → `repository.x3no.fjord`), a kolejne wersje skórki będą aktualizowane automatycznie.

## English

Fjord is an independent Kodi 21 skin inspired by Apple TV 4K and tvOS. It features a modern home screen, movie and TV hub, recommendations, YouTube and TVP VOD integration, live TV, control centre and a redesigned settings experience.

**Live TV → Web TV** includes 16 Polish internet streams. Select a channel to connect. Existing PVR sources and their programme guides stay separate. Availability depends on each broadcaster and region.

### Installation

1. Download the latest ZIP from [Releases](https://github.com/x3no-eu/Fjord/releases).
2. In Kodi: **Add-ons → Install from zip file → Fjord**.
3. Enable the skin in **Settings → Interface → Skin**.

## Projekt

- **Wersja:** 0.6.3
- **Add-on ID:** `skin.x3no.fjord`
- **Status:** Pre-release
- **Autor:** X3nO.eu
- **Bazuje na:** Estuary 4.0.0 (Team Kodi, GPL-2.0)

## Licencja

Kod: GNU General Public License v2.0. Grafiki i zasoby: CC BY-SA 4.0. Autorstwo Estuary i Team Kodi zostało zachowane.

**Designed for your living room. Built for Kodi.**
