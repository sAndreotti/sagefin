# Sagefin

Tema scuro per **Jellyfin 10.11** (sage + Jellyfin), con accento verde salvia e un'impostazione da piattaforma di
streaming: fondo quasi nero, poster piatti in file orizzontali, titoli di sezione grandi, pagina del
titolo con fondale sfumato e un pulsante «Riproduci» pieno.

![Home](screenshots/home.png)
![Pagina del titolo](screenshots/titolo.png)

## Installazione

Dashboard → **Generale** → **CSS personalizzato**, incolla e salva:

```css
@import url("https://cdn.jsdelivr.net/gh/sAndreotti/sagefin@v1.3.0/sagefin.css");
```

Il tema si appoggia al tema **Dark** di Jellyfin (Impostazioni → Display → Tema). Ricarica la
pagina con Ctrl/Cmd+Maiusc+R. Per toglierlo basta svuotare il campo.

La versione nell'URL è fissata: un aggiornamento del tema non cambia la tua istanza finché non
cambi tu il tag.

## Home in stile streaming (plugin)

Sagefin veste anche due plugin che trasformano la home: un banner in evidenza in cima, poi
«Continua a guardare» (con Next Up dentro) e una riga per libreria.

| Plugin | Ruolo |
|---|---|
| [Media Bar Enhanced](https://github.com/CodeDevMLH/jellyfin-plugin-media-bar-enhanced) | il banner: sfumatura sul fondo del tema, «Riproduci» pieno in salvia, pulsanti bordati, trattini al posto dei pallini |
| [Home Screen Sections](https://github.com/IAmParadox27/jellyfin-plugin-home-sections) | sezioni e ordine, con la sezione unita Continua a guardare + Next Up; usa le card di Jellyfin, già vestite dal tema |

I plugin funzionano nel browser e nelle app che usano l'interfaccia web (Android, iOS, Jellyfin
Media Player), non nelle app TV native: lì resta la home di Jellyfin con il tema.

## Variante: caricamento con gradiente

Fra un episodio e l'altro Jellyfin mostra il fondale del titolo mentre il video carica. Con questa
variante, al suo posto c'è un gradiente fra il salvia e il nero, con la rotellina al centro:

![Caricamento](screenshots/caricamento.png)

```css
@import url("https://cdn.jsdelivr.net/gh/sAndreotti/sagefin@v1.3.0/sagefin.css");
@import url("https://cdn.jsdelivr.net/gh/sAndreotti/sagefin@v1.3.0/extras/caricamento-gradiente.css");
```

Il fondale è l'attributo `poster` del `<video>`, che il CSS non può sostituire: la variante copre
lo schermo solo mentre è attiva la rotellina di caricamento (`.docspinner.mdlSpinnerActive`, che
Jellyfin toglie quando il video parte). Usa solo il selettore fra fratelli `~`, senza `:has()`,
quindi funziona anche sulle TV Samsung con Tizen 7 (Chromium 94). Funziona anche senza il tema.

## Personalizzare

Dopo l'`@import` puoi ridefinire le variabili:

```css
:root {
    --sagefin-accent: #7fa37a;          /* verde più deciso */
    --sagefin-accent-hover: #9bbf95;
    --sagefin-play-label: "Play";       /* testo del pulsante principale */
    --sagefin-radius: 0;                /* angoli vivi */
}
```

| Variabile | Uso |
|---|---|
| `--sagefin-bg`, `--sagefin-surface`, `--sagefin-surface-2`, `--sagefin-line` | fondo, pannelli, bordi |
| `--sagefin-text`, `--sagefin-muted` | testo principale e secondario |
| `--sagefin-accent`, `--sagefin-accent-hover`, `--sagefin-on-accent` | accento e testo sopra l'accento |
| `--sagefin-play-label` | etichetta del pulsante «Riproduci» nella pagina del titolo |
| `--sagefin-radius` | arrotondamento di poster, pulsanti e campi |

## Cosa cambia

- **Barra in alto** trasparente sopra il banner e i fondali quando sei in cima alla pagina, piena
  appena scorri; scheda attiva sottolineata in salvia, logo di Jellyfin in bianco.
- **Poster** con angoli quasi vivi, titolo allineato a sinistra sotto l'immagine, al passaggio del
  mouse si alzano con una barra salvia; barra di avanzamento sottile e piena.
- **Pagina del titolo**: fondale più alto con sfumatura da sinistra e dal basso, titolo in
  grassetto, «Riproduci» come pulsante pieno, azioni secondarie bordate.
- Indicatori, caselle, campi, menu laterale, guida TV e lettore: l'azzurro di Jellyfin diventa
  salvia.
- Font **Lato** da jsDelivr ([Fontsource](https://fontsource.org)), niente Google Fonts.
- Rotellina di caricamento in salvia.
- `prefers-reduced-motion` rispettato.

## Anteprima

`preview/index.html` riproduce la struttura HTML di jellyfin-web 10.11.8 (home e pagina del
titolo) con una base che imita il tema Dark, più un interruttore per confrontare il prima e il
dopo. I poster sono disegni astratti con titoli inventati. È un'approssimazione: il riferimento
resta Jellyfin vero.

```sh
python3 tools/build_preview.py     # rigenera preview/index.html da sagefin.css
```

## Licenza

MIT
