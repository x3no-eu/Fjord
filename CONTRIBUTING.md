# Jak rozwijać Fjord

Zacznij od osobnej gałęzi. W opisie pull requestu podaj wersję Kodi, urządzenie i sposób sprawdzenia zmian. Przy zmianach wyglądu dołącz zrzuty przed i po zmianie.

## Testy lokalne

W katalogu projektu uruchom poniższe polecenia z Pythonem 3.9 lub nowszym. Katalog wynikowy musi być nowy.

```sh
clear
python3 scripts/package.py site
```

Skrypt sprawdza XML, adresy i logotypy Web TV oraz zawartość obu ZIP-ów. Po edycji playlisty uruchom `python3 scripts/build_webtv.py`. Przy zmianie liczby stacji dostosuj też liczbę wierszy w panelu 1161.

W Kodi sprawdź nawigację pilotem, przycisk Wstecz, otwieranie ustawień i powrót z odtwarzacza. Usuń z logów dane kont, tokeny i adresy prywatnych playlist.

## Wydania testowe

Zmiany w main aktualizują kanał testowy Pages. Przed publikacją podnieś wersję w addon.xml, zaktualizuj opis, odnośniki README i plik docs/releases/X.Y.Z.md. Tag vX.Y.Z na sprawdzonym commicie tworzy wydanie testowe z dwiema paczkami ZIP. Nie przesuwaj opublikowanych tagów.
