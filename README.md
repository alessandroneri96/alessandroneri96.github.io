# Sito personale di Alessandro Neri

Sito statico in italiano e inglese: home, metodi, progetti, pubblicazioni, chi sono.
Pubblicato con GitHub Pages dalla cartella `docs/`.

## Struttura

```
docs/          il sito pubblicato (non modificare a mano le pagine: si rigenerano)
  index.html   rimanda alla versione italiana
  it/ en/      le 5 pagine per lingua
  assets/      stili, script, ritratto
src/           i sorgenti da modificare
  it/ en/      testi delle pagine e parti comuni (_layout, _header, _contatti)
  shared/      elenchi delle pubblicazioni
  style.css    stile e animazioni
  build.py     genera docs/ dai sorgenti
```

## Modificare il sito

1. Cambia i testi in `src/it/` e `src/en/` (o lo stile in `src/style.css`).
2. Rigenera le pagine:

   ```
   python src/build.py
   ```

3. Controlla in locale aprendo `docs/index.html`, oppure con un piccolo server:

   ```
   python -m http.server 8765 --directory docs
   ```

   e poi `http://localhost:8765`.
4. Pubblica con GitHub Desktop (Commit, poi Push) o da terminale:

   ```
   git add -A
   git commit -m "Aggiorna il sito"
   git push
   ```

   GitHub Pages aggiorna il sito da solo entro un paio di minuti.

## Note

- I testi non usano il trattino lungo: `build.py` si ferma se ne trova uno.
- Le animazioni hanno un bottone di pausa e si fermano con l'impostazione "riduci movimento".
- Stili e script di base in `docs/assets/kit/` vengono dal kit taste-skill: non modificarli.
