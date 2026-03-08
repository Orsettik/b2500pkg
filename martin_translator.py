import yaml
import re
import os
from pathlib import Path

@service
def translate_martin():
    """
    Traduce name:, title:, heading: nei file yaml del pacchetto b2500
    e nella dashboard (de -> it).
    Compatibile con pyscript di Home Assistant.
    """
    PACKAGE_DIR    = Path("/config/packages/b2500pkg")
    DASHBOARD_FILE = Path("/config/dashboards/b2500pkg_dashboard.yaml")
    TRANSLATION_FILE = Path("/config/b2500pkg_localization.yaml")
    MISSING_FILE   = Path("/config/pyscript/missing_translations.yaml")

    # ------------------------------------------------------------------ #
    # 1. Carica traduzioni
    # ------------------------------------------------------------------ #
    if not TRANSLATION_FILE.exists():
        log.error(f"File traduzioni non trovato: {TRANSLATION_FILE}")
        return

    raw = os.popen(f'cat "{TRANSLATION_FILE}"').read()
    if not raw:
        log.error("File traduzioni vuoto o non leggibile.")
        return

    data = yaml.safe_load(raw) or {}
    translations = {}
    for key, value in data.items():
        if isinstance(value, dict) and "de" in value and "it" in value:
            de_text = str(value["de"]).strip()
            it_text = str(value["it"]).strip()
            if de_text and it_text:
                translations[de_text] = it_text

    if not translations:
        log.warning("Nessuna traduzione caricata.")
        return

    log.info(f"Caricate {len(translations)} traduzioni.")
    italian_values = set(translations.values())

    # ------------------------------------------------------------------ #
    # 2. Pattern di ricerca
    # ------------------------------------------------------------------ #
    pattern_name    = re.compile(
        r'^(?P<indent>\s*)(?P<dash>-\s*)?name:\s*'
        r'(?P<q>["\']?)(?P<text>[^\n\'"#]+?)(?P=q)\s*(?:#.*)?$'
    )
    pattern_title   = re.compile(
        r'^(?P<indent>\s*)(?P<dash>-\s*)?title:\s*'
        r'(?P<q>["\']?)(?P<text>[^\n\'"#]+?)(?P=q)\s*(?:#.*)?$'
    )
    pattern_heading = re.compile(
        r'^(?P<indent>\s*)(?P<dash>-\s*)?heading:\s*'
        r'(?P<q>["\']?)(?P<text>[^\n\'"#]+?)(?P=q)\s*(?:#.*)?$'
    )
    pattern_json = re.compile(
        r'^(?P<indent>\s*)"name":\s*"(?P<text>[^"]+)",?\s*$'
    )

    translated_count = 0
    missing = {}

    # ------------------------------------------------------------------ #
    # 3. Funzione di traduzione per singola riga
    # ------------------------------------------------------------------ #
    def translate_line(line, patterns):
        stripped = line.rstrip('\n')
        for pattern in patterns:
            match = pattern.match(stripped)
            if not match:
                continue
            indent = match.group("indent")
            dash   = match.group("dash") if "dash" in pattern.groupindex else ""
            dash   = dash if dash else ""
            text   = match.group("text").strip()

            parts = text.split(" ", 1)
            if len(parts) == 2 and re.match(r"^B\d{2}$", parts[0]):
                prefix = parts[0] + " "
                label  = parts[1]
            else:
                prefix = ""
                label  = text

            if label in italian_values:
                return None

            if label in translations:
                new_text = f'{prefix}{translations[label]}'
                if '"name":' in pattern.pattern:
                    trailing = "," if stripped.rstrip().endswith(",") else ""
                    return f'{indent}"name": "{new_text}"{trailing}\n'
                elif 'title' in pattern.pattern:
                    return f'{indent}{dash}title: "{new_text}"\n'
                elif 'heading' in pattern.pattern:
                    return f'{indent}{dash}heading: "{new_text}"\n'
                else:
                    return f'{indent}{dash}name: "{new_text}"\n'
            else:
                key_missing = re.sub(r'\W+', '_', label.lower()).strip("_")
                if key_missing not in missing:
                    missing[key_missing] = {"de": label, "it": ""}
                return None
        return None

    # ------------------------------------------------------------------ #
    # 4. Funzione scrittura file tramite os.popen tee (nessun escaping!)
    # ------------------------------------------------------------------ #
    def write_file(filepath, content):
        pipe = os.popen(f'tee "{filepath}"', 'w')
        pipe.write(content)
        pipe.close()

    # ------------------------------------------------------------------ #
    # 5. Processa file del pacchetto (name: + "name":)
    # ------------------------------------------------------------------ #
    yaml_files = list(PACKAGE_DIR.rglob("*.yaml"))
    if not yaml_files:
        log.warning(f"Nessun file .yaml trovato in {PACKAGE_DIR}")
    else:
        log.info(f"File da esaminare: {len(yaml_files)}")
        for file in yaml_files:
            content = os.popen(f'cat "{file}"').read()
            if not content:
                continue
            lines = content.splitlines(keepends=True)
            new_lines = []
            file_changed = False
            for line in lines:
                result = translate_line(line, [pattern_name, pattern_json])
                if result is not None:
                    new_lines.append(result)
                    translated_count += 1
                    file_changed = True
                else:
                    new_lines.append(line)
            if file_changed:
                write_file(str(file), "".join(new_lines))
                log.info(f"✔ Tradotto: {file.name}")

    # ------------------------------------------------------------------ #
    # 6. Processa la dashboard (title: + heading:)
    # ------------------------------------------------------------------ #
    if DASHBOARD_FILE.exists():
        content = os.popen(f'cat "{DASHBOARD_FILE}"').read()
        if content:
            lines = content.splitlines(keepends=True)
            new_lines = []
            file_changed = False
            for line in lines:
                result = translate_line(line, [pattern_title, pattern_heading])
                if result is not None:
                    new_lines.append(result)
                    translated_count += 1
                    file_changed = True
                else:
                    new_lines.append(line)
            if file_changed:
                write_file(str(DASHBOARD_FILE), "".join(new_lines))
                log.info("✔ Dashboard tradotta.")
            else:
                log.info("Dashboard: nessuna traduzione necessaria.")
    else:
        log.warning(f"Dashboard non trovata: {DASHBOARD_FILE}")

    # ------------------------------------------------------------------ #
    # 7. Salva traduzioni mancanti
    # ------------------------------------------------------------------ #
    if missing:
        yaml_text = yaml.dump(missing, allow_unicode=True, sort_keys=True)
        os.system(f'mkdir -p "{MISSING_FILE.parent}"')
        write_file(str(MISSING_FILE), yaml_text)
        log.warning(f"⚠ {len(missing)} traduzioni mancanti salvate in {MISSING_FILE.name}")
    else:
        log.info("✔ Nessuna traduzione mancante!")

    log.info(f"✔ MartinTranslator completato — {translated_count} testi tradotti")
