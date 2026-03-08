# ☀️ b2500pkg-it — Traduzione italiana per Home Assistant

> Pacchetto di traduzione tedesco → italiano per il progetto **b2500pkg** di [Martin0475](https://github.com/Martin0475/b2500pkg)

**a cura di [Marco Orsini (orsettik)](https://github.com/orsettik) & Claude (Anthropic)**

---

## 📋 Descrizione

Questo repository contiene i file necessari per tradurre in italiano il pacchetto Home Assistant **b2500pkg**, che gestisce le batterie fotovoltaiche **Marstek B2500**.

Il pacchetto originale è in tedesco. Con questi file avrai dashboard, automazioni ed entità con nomi in italiano.

---

## 🙏 Ringraziamenti

Un ringraziamento speciale a **Martin0475**, autore del pacchetto originale, che lo mantiene e aggiorna con grande dedizione.

- 📦 Repository originale: [github.com/Martin0475/b2500pkg](https://github.com/Martin0475/b2500pkg)
- 💬 Forum di discussione: [photovoltaikforum.com](https://www.photovoltaikforum.com/thread/243504-b2500-integration-in-homeassistant-package-by-martin0475/)
- 👥 Gruppo Facebook: Mini fotovoltaico da balcone

---

## 📁 File inclusi

| File | Destinazione | Descrizione |
|------|-------------|-------------|
| `martin_translator.py` | `/config/pyscript/` | Script pyscript che esegue la traduzione |
| `b2500pkg_localization.yaml` | `/config/` | Dizionario tedesco → italiano (600+ voci) |
| `b2500_manutenzione.yaml` | `/config/dashboards/` | Dashboard con pulsante di avvio |
| `b2500pkg_traduzione_README.docx` | — | Guida completa all'installazione |

---

## ⚙️ Prerequisiti

- Home Assistant con **HACS** installato
- Pacchetto **b2500pkg** di Martin0475 già installato e funzionante
- Addon **pyscript** installato da HACS

---

## 🚀 Installazione rapida

### 1. Installa pyscript da HACS

Cerca `pyscript` in HACS → Integrazioni e installalo.

Aggiungi in `/config/configuration.yaml`:

```yaml
pyscript:
  allow_all_imports: true
  hass_is_global: true
```

### 2. Copia i file

```
martin_translator.py        →  /config/pyscript/martin_translator.py
b2500pkg_localization.yaml  →  /config/b2500pkg_localization.yaml
b2500_manutenzione.yaml     →  /config/dashboards/b2500_manutenzione.yaml
```

> ⚠️ Il file `b2500pkg_localization.yaml` va in `/config/` (radice), **NON** in `/config/packages/`

### 3. Registra la dashboard

Aggiungi in `/config/configuration.yaml`:

```yaml
lovelace:
  dashboards:
    b2500-manutenzione:
      mode: yaml
      title: "B2500 Manutenzione"
      icon: mdi:wrench
      show_in_sidebar: true
      filename: dashboards/b2500_manutenzione.yaml
```

### 4. Riavvia Home Assistant

### 5. Avvia la traduzione

Apri la dashboard **B2500 Manutenzione** dalla barra laterale e premi il pulsante **"Aggiorna traduzioni"**.

---

## 🔄 Aggiornamenti del pacchetto originale

Quando Martin rilascia una nuova versione di b2500pkg:

1. Aggiorna il pacchetto originale
2. Riavvia Home Assistant
3. Premi **"Aggiorna traduzioni"** nella dashboard di manutenzione
4. Riavvia di nuovo Home Assistant

---

## ⚠️ Disclaimer

L'utilizzo di questo pacchetto è a **completa responsabilità dell'utente**.  
Gli autori non si assumono alcuna responsabilità per danni, malfunzionamenti o perdite di dati.  
**Fare sempre un backup della configurazione prima di procedere.**

---

## 📖 Guida completa

Per istruzioni dettagliate, risoluzione problemi e spiegazioni passo per passo, scarica la guida completa: [b2500pkg_traduzione_README.docx](./b2500pkg_traduzione_README.docx)

---

*Buona produzione fotovoltaica! ☀️🔋*
