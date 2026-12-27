#!/bin/bash
set -e

mkdir -p .github/workflows .github/ISSUE_TEMPLATE docs/screenshots repository.x3no.fjord

cat > .github/workflows/validate-and-release.yml << 'EOF'
name: Validate and Release
on:
  push:
    branches: [main]
    tags: ['v*']
  pull_request:
    branches: [main]
permissions:
  contents: write
jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Install xmllint
        run: sudo apt-get update && sudo apt-get install -y libxml2-utils
      - name: Validate XML files
        run: find skin.x3no.fjord -name "*.xml" -exec xmllint --noout {} \;
      - name: Check addon.xml version matches tag
        if: startsWith(github.ref, 'refs/tags/v')
        run: |
          TAG_VERSION=${GITHUB_REF#refs/tags/v}
          ADDON_VERSION=$(grep -oP '(?<=<addon[^>]*version=")[^"]+' skin.x3no.fjord/addon.xml | head -1)
          [ "$TAG_VERSION" = "$ADDON_VERSION" ] || exit 1
  release:
    needs: validate
    if: startsWith(github.ref, 'refs/tags/v')
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - name: Build skin ZIP
        run: |
          VERSION=${GITHUB_REF#refs/tags/v}
          zip -r "skin.x3no.fjord-${VERSION}.zip" skin.x3no.fjord -x "*.git*" "*.DS_Store"
      - name: Create GitHub Release
        uses: softprops/action-gh-release@v2
        with:
          files: skin.x3no.fjord-*.zip
          generate_release_notes: true
EOF

cat > .github/ISSUE_TEMPLATE/bug_report.md << 'EOF'
---
name: 🐛 Zgłoszenie błędu
about: Zgłoś problem ze skórką Fjord
title: '[BUG] '
labels: bug
---
**Wersja Kodi:**
**Platforma:**
**Wersja Fjord:**
**Opis błędu:**
**Kroki do odtworzenia:**
1.
2.
3.
**Oczekiwane zachowanie:**
**Zrzuty ekranu / logi:**
EOF

cat > .github/ISSUE_TEMPLATE/feature_request.md << 'EOF'
---
name: ✨ Propozycja funkcji
about: Zaproponuj nową funkcję lub ulepszenie
title: '[FEATURE] '
labels: enhancement
---
**Opis funkcji:**
**Uzasadnienie:**
**Proponowane rozwiązanie:**
EOF

cat > repository.x3no.fjord/addon.xml << 'EOF'
<?xml version="1.0" encoding="UTF-8"?>
<addon id="repository.x3no.fjord" name="X3nO Fjord Repository" version="1.0.0" provider-name="X3nO.eu">
  <extension point="xbmc.addon.repository" name="X3nO Fjord Repository">
    <info compressed="false">https://x3no-eu.github.io/Fjord/zips/addons.xml</info>
    <checksum>https://x3no-eu.github.io/Fjord/zips/addons.xml.md5</checksum>
    <datadir zip="true">https://x3no-eu.github.io/Fjord/zips/</datadir>
  </extension>
  <extension point="xbmc.addon.metadata">
    <summary lang="pl_PL">Oficjalne repozytorium skórki Fjord</summary>
    <summary lang="en_GB">Official Fjord skin repository</summary>
    <description lang="pl_PL">Automatyczne aktualizacje skórki Fjord dla Kodi 21.</description>
    <description lang="en_GB">Automatic updates for Fjord skin on Kodi 21.</description>
    <platform>all</platform>
  </extension>
</addon>
EOF

cp -f skin.x3no.fjord/resources/icon.png repository.x3no.fjord/icon.png
cp -f skin.x3no.fjord/resources/fjord.jpg repository.x3no.fjord/fanart.jpg

echo "=== GOTOWE ==="
ls -la .github/workflows .github/ISSUE_TEMPLATE repository.x3no.fjord
