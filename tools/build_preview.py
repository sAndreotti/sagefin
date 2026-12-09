#!/usr/bin/env python3
"""Genera preview/index.html: la home e la pagina di un titolo di Jellyfin 10.11 con la stessa
struttura HTML di jellyfin-web (skinHeader, verticalSection, card, detailRibbon…), una base che
imita il tema «Dark» predefinito e sagefin.css sopra, attivabile con un interruttore.

I poster sono disegni astratti generati qui, con titoli inventati.

    python3 tools/build_preview.py            # preview/index.html (font da jsDelivr)
    python3 tools/build_preview.py --fonts D  # come sopra ma con i font locali in D (screenshot)
"""
import html
import pathlib
import random
import sys
from urllib.parse import quote

ROOT = pathlib.Path(__file__).resolve().parent.parent

TITLES = [
    ("Lanterne di Kiro", "2024 · 2 stagioni"), ("Il guardiano del faro", "2023 · 24 episodi"),
    ("Mareggiata", "2025 · 12 episodi"), ("Ali di carta", "2022 · Film"),
    ("Ultima fermata Akibe", "2024 · 13 episodi"), ("Ronin del vapore", "2021 · 3 stagioni"),
    ("Giardino d'inverno", "2025 · 10 episodi"), ("Codice Hanabi", "2023 · 26 episodi"),
    ("La volpe e il ciliegio", "2020 · Film"), ("Cronache di Vetro", "2024 · 12 episodi"),
    ("Sette lune", "2022 · 2 stagioni"), ("Piccola officina", "2025 · 8 episodi"),
]
PALETTES = [
    ("#1d3b4a", "#e8a04c", "#0f1f28"), ("#3a2b4f", "#f2d27a", "#1a1426"),
    ("#2f4a3a", "#c9e4b4", "#142019"), ("#4a2a2a", "#f08a5d", "#200f0f"),
    ("#23324d", "#9ec5ff", "#0e1424"), ("#3d3a2a", "#f5e3a3", "#1c1a10"),
    ("#2a4148", "#8fd3c7", "#0f1d20"), ("#47304a", "#ff9fb2", "#1f1220"),
]


def poster(i):
    """Poster astratto 2:3 in SVG: cielo, sole/luna, due catene di colline."""
    bg, accent, deep = PALETTES[i % len(PALETTES)]
    r = random.Random(i * 7 + 3)
    cx, cy, rad = r.randint(40, 160), r.randint(50, 120), r.randint(26, 48)
    h1 = " ".join(f"{x},{r.randint(170, 220)}" for x in range(0, 201, 25))
    h2 = " ".join(f"{x},{r.randint(215, 260)}" for x in range(0, 201, 20))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 300">'
           f'<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{bg}"/>'
           f'<stop offset="1" stop-color="{deep}"/></linearGradient></defs>'
           f'<rect width="200" height="300" fill="url(#g)"/>'
           f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{accent}" opacity=".9"/>'
           f'<polygon points="0,300 {h1} 200,300" fill="{deep}" opacity=".75"/>'
           f'<polygon points="0,300 {h2} 200,300" fill="#000" opacity=".55"/></svg>')
    return "data:image/svg+xml," + quote(svg)


def wide_art(i):
    """Immagine 16:9 astratta per le card orizzontali (fondale dell'episodio)."""
    bg, accent, deep = PALETTES[(i + 3) % len(PALETTES)]
    r = random.Random(i * 11 + 5)
    cx, cy, rad = r.randint(120, 300), r.randint(40, 90), r.randint(22, 40)
    h1 = " ".join(f"{x},{r.randint(120, 160)}" for x in range(0, 321, 40))
    h2 = " ".join(f"{x},{r.randint(150, 175)}" for x in range(0, 321, 32))
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 320 180">'
           f'<defs><linearGradient id="g" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{bg}"/>'
           f'<stop offset="1" stop-color="{deep}"/></linearGradient></defs>'
           f'<rect width="320" height="180" fill="url(#g)"/>'
           f'<circle cx="{cx}" cy="{cy}" r="{rad}" fill="{accent}" opacity=".85"/>'
           f'<polygon points="0,180 {h1} 320,180" fill="{deep}" opacity=".8"/>'
           f'<polygon points="0,180 {h2} 320,180" fill="#000" opacity=".5"/></svg>')
    return "data:image/svg+xml," + quote(svg)


def backdrop():
    svg = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1600 700" preserveAspectRatio="xMidYMid slice">'
           '<defs><linearGradient id="s" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#2b3f4d"/>'
           '<stop offset=".6" stop-color="#c98a5a"/><stop offset="1" stop-color="#3a2a2a"/></linearGradient></defs>'
           '<rect width="1600" height="700" fill="url(#s)"/>'
           '<circle cx="1120" cy="390" r="120" fill="#f6c27a" opacity=".85"/>'
           '<polygon points="0,700 0,470 220,420 420,480 640,400 880,470 1100,430 1350,480 1600,440 1600,700" '
           'fill="#1d2a30"/>'
           '<polygon points="0,700 0,560 300,520 560,580 820,540 1080,590 1340,550 1600,600 1600,700" '
           'fill="#0f1619"/>'
           '<rect x="1180" y="300" width="14" height="260" fill="#0f1619"/>'
           '<polygon points="1166,300 1208,300 1187,262" fill="#0f1619"/></svg>')
    return "data:image/svg+xml," + quote(svg)


def card(i, progress=None, count=None, played=False, footer=True):
    t, sub = TITLES[i % len(TITLES)]
    ind = ""
    if count:
        ind = f'<div class="cardIndicators"><div class="countIndicator indicator">{count}</div></div>'
    elif played:
        ind = ('<div class="cardIndicators"><div class="playedIndicator indicator">'
               '<span class="material-icons indicatorIcon check"></span></div></div>')
    bar = ""
    if progress:
        bar = (f'<div class="innerCardFooter fullInnerCardFooter"><div class="itemProgressBar">'
               f'<div class="itemProgressBarForeground" style="width:{progress}%"></div></div></div>')
    return (f'<div class="card overflowPortraitCard card-hoverable card-withuserdata" tabindex="0">'
            f'<div class="cardBox cardBox-bottompadded"><div class="cardScalable">'
            f'<div class="cardPadder cardPadder-overflowPortrait"></div>'
            f'<a class="cardImageContainer coveredImage cardContent itemAction" '
            f'style="background-image:url(&quot;{poster(i)}&quot;)">{ind}{bar}</a>'
            f'<div class="cardOverlayContainer itemAction"><button class="cardOverlayButton '
            f'cardOverlayButton-hover cardOverlayFab-primary" title="Riproduci">'
            f'<span class="material-icons cardOverlayButtonIcon play_arrow"></span></button></div>'
            f'</div>' + (f'<div class="cardFooter"><div class="cardText cardTextCentered cardText-first">'
                         f'{html.escape(t)}</div><div class="cardText cardTextCentered cardText-secondary">'
                         f'{sub}</div></div>' if footer else '') + '</div></div>')


def wide_card(i, title, sub, progress=None):
    bar = ""
    if progress:
        bar = (f'<div class="innerCardFooter fullInnerCardFooter"><div class="itemProgressBar">'
               f'<div class="itemProgressBarForeground" style="width:{progress}%"></div></div></div>')
    return (f'<div class="card overflowBackdropCard card-hoverable card-withuserdata" tabindex="0">'
            f'<div class="cardBox cardBox-bottompadded"><div class="cardScalable">'
            f'<div class="cardPadder cardPadder-overflowBackdrop"></div>'
            f'<a class="cardImageContainer coveredImage cardContent itemAction" '
            f'style="background-image:url(&quot;{wide_art(i)}&quot;)">{bar}</a>'
            f'<div class="cardOverlayContainer itemAction"><button class="cardOverlayButton '
            f'cardOverlayButton-hover cardOverlayFab-primary" title="Riproduci">'
            f'<span class="material-icons cardOverlayButtonIcon play_arrow"></span></button></div>'
            f'</div><div class="cardFooter"><div class="cardText cardTextCentered cardText-first">'
            f'{html.escape(title)}</div><div class="cardText cardTextCentered cardText-secondary">'
            f'{html.escape(sub)}</div></div></div></div>')


def hero():
    """Banner di Media Bar Enhanced: stessa struttura DOM del plugin (slide, backdrop-container,
    gradient-overlay, logo-container, plot, info, genre, button-container, dots)."""
    dots = "".join(f'<span class="dot{" active" if n == 0 else ""}"></span>' for n in range(5))
    return (
        '<div id="slides-container"><div class="slide active" tabindex="0">'
        '<div class="logo-container"><div class="logo-title-fallback">Il guardiano del faro</div></div>'
        f'<div class="backdrop-container"><img class="backdrop high-quality" alt="" src="{backdrop()}">'
        '<div class="backdrop-overlay"></div></div><div class="gradient-overlay"></div>'
        '<div class="plot-container"><div class="plot">Su un\'isola dove le navi non attraccano più, una '
        'ragazza eredita il faro del nonno e scopre che la sua luce tiene lontano qualcosa che sale dal '
        'mare ogni notte di luna nuova.</div></div>'
        '<div class="info-container"><div class="misc-info"><div class="star-rating-container">'
        '<span class="material-icons community-rating-star star"></span>8.4</div>'
        '<span class="material-icons fiber_manual_record separator-icon"></span><div class="date">2023</div>'
        '<span class="material-icons fiber_manual_record separator-icon"></span>'
        '<div class="age-rating mediaInfoOfficialRating">T</div></div></div>'
        '<div class="genre">Avventura <span class="material-icons fiber_manual_record separator-icon"></span>'
        ' Mistero <span class="material-icons fiber_manual_record separator-icon"></span> Fantasy</div>'
        '<div class="button-container"><button class="detailButton detail-button" title="Dettagli"></button><button class="detailButton btnPlay play-button">'
        '<span class="play-text">Riproduci</span></button>'
        '<button class="favorite-button" title="Preferito"></button></div></div>'
        f'<div class="dots-container">{dots}</div></div>')


def section(title, cards):
    return (f'<div class="verticalSection"><div class="sectionTitleContainer sectionTitleContainer-cards '
            f'padded-left"><a class="sectionTitleTextButton"><h2 class="sectionTitle sectionTitle-cards">'
            f'{title}</h2><span class="material-icons chevron_right"></span></a></div>'
            f'<div class="emby-scroller"><div class="itemsContainer scrollSlider">{"".join(cards)}</div>'
            f'</div></div>')


def header(active):
    tabs = "".join(
        f'<button class="emby-tab-button emby-button{" emby-tab-button-active" if n == active else ""}">'
        f'<div class="emby-button-foreground">{n}</div></button>' for n in ("Home", "Preferiti"))
    return ('<div class="skinHeader skinHeader-withBackground headroom headroom--top"><div class="headerTop">'
            '<div class="headerLeft"><button class="headerButton paper-icon-button-light">'
            '<span class="material-icons menu"></span></button><h3 class="pageTitle">Jellyfin</h3></div>'
            '<div class="headerRight"><button class="headerButton paper-icon-button-light">'
            '<span class="material-icons search"></span></button><button class="headerButton '
            'paper-icon-button-light"><span class="material-icons cast"></span></button>'
            '<button class="headerButton paper-icon-button-light"><span class="material-icons person">'
            f'</span></button></div></div><div class="headerTabs sectionTabs"><div class="emby-tabs-slider">'
            f'{tabs}</div></div></div>')


def home():
    cont = [wide_card(0, "Il guardiano del faro", "S1:E19 · La cantina", 62),
            wide_card(1, "Ronin del vapore", "S2:E21 · Il ponte di ferro", 18),
            wide_card(2, "Codice Hanabi", "S1:E26 · Traditore", None),
            wide_card(3, "Mareggiata", "S1:E2 · L'addestramento", None),
            wide_card(4, "Sette lune", "S1:E1 · La fine del viaggio", None),
            wide_card(5, "Piccola officina", "S2:E8 · Cappello bianco", None)]
    return (header("Home") + '<div class="page homePage">' + hero()
            + '<div class="homeSectionsContainer">'
            + section("Continua a guardare", cont)
            + section("Ultimi in Anime", [card(i, count=c) for i, c in
                                         enumerate((3, None, 12, None, 1, 5, None, 2))])
            + section("Ultimi in Serie TV", [card(i + 5) for i in range(8)])
            + section("Ultimi in Film", [card(i + 2, played=i % 3 == 0) for i in range(8)])
            + '</div></div>')


def details():
    buttons = "".join(
        f'<button class="button-flat {cls} detailButton" title="{t}"><div class="detailButton-content">'
        f'<span class="material-icons detailButton-icon {icon}"></span>{label}</div></button>'
        for cls, t, icon, label in (
            ("btnPlay", "Riproduci", "play_arrow", ""),
            ("btnPlayTrailer", "Trailer", "theaters", ""), ("btnPlaystate", "Visto", "check", ""),
            ("btnUserRating", "Preferito", "favorite", ""), ("btnMoreCommands", "Altro", "more_vert", "")))
    return (header("") + '<div class="page libraryPage itemDetailPage selfBackdropPage">'
            f'<div class="itemBackdrop" style="background-image:url(&quot;{backdrop()}&quot;)"></div>'
            '<div class="detailPageWrapperContainer"><div class="detailPagePrimaryContainer">'
            '<div class="detailRibbon padded-left padded-right"><div class="detailImageContainer">'
            f'{card(1, footer=False)}</div><div class="infoWrapper"><div class="nameContainer">'
            '<h1 class="itemName infoText parentNameLast">Il guardiano del faro</h1></div>'
            '<div class="itemMiscInfo itemMiscInfo-primary"><div class="mediaInfoItem">2023</div>'
            '<div class="mediaInfoItem mediaInfoOfficialRating">T</div><div class="mediaInfoItem">24 episodi'
            '</div><div class="mediaInfoItem">Avventura, Mistero</div></div></div>'
            f'<div class="mainDetailButtons">{buttons}</div></div></div>'
            '<div class="detailPagePrimaryContent padded-right"><div class="detailSection">'
            '<p class="overview">Su un\'isola dove le navi non attraccano più, una ragazza eredita il faro '
            'del nonno e scopre che la sua luce non guida le barche: tiene lontano qualcosa che sale dal '
            'mare ogni notte di luna nuova.</p></div>'
            + section("Stagioni", [card(i + 1) for i in range(2)])
            + section("Altri titoli simili", [card(i + 6) for i in range(7)]) + '</div></div></div>')


BASE = """
/* Base: imita il tema «Dark» predefinito di Jellyfin 10.11 (solo per questa anteprima) */
*{box-sizing:border-box} html{background:#101010;color:rgba(255,255,255,.8);
font-family:"Noto Sans",system-ui,sans-serif;font-size:15px} body{margin:0}
button{font:inherit;color:inherit;background:none;border:0;cursor:pointer}
a{color:inherit;text-decoration:none}
.material-icons{font-family:"Material Icons";font-weight:normal;font-style:normal;font-size:24px;
line-height:1;display:inline-block;-webkit-font-feature-settings:"liga";font-feature-settings:"liga"}
.material-icons.menu::before{content:"menu"} .material-icons.search::before{content:"search"}
.material-icons.cast::before{content:"cast"} .material-icons.person::before{content:"person"}
.material-icons.play_arrow::before{content:"play_arrow"} .material-icons.check::before{content:"check"}
.material-icons.theaters::before{content:"theaters"} .material-icons.favorite::before{content:"favorite"}
.material-icons.more_vert::before{content:"more_vert"} .material-icons.chevron_right::before{content:"chevron_right"}
.skinHeader{position:fixed;top:0;left:0;right:0;z-index:10;background:#202020}
.page{padding-top:6.6em}.homePage,.itemDetailPage{padding-top:0}
.headerTop{display:flex;align-items:center;justify-content:space-between;padding:.35em .6em}
.headerLeft,.headerRight{display:flex;align-items:center;gap:.2em}
.pageTitle{margin:0 0 0 .4em;font-size:1.2em;font-weight:400}
.paper-icon-button-light{padding:.45em;border-radius:50%;color:inherit}
.headerTabs{display:flex;justify-content:center}
.emby-tab-button{padding:.9em 1.4em;font-size:.95em;color:#999;background:transparent;border:0}
.emby-tab-button-active{color:#fff}
.padded-left{padding-left:3.3%} .padded-right{padding-right:3.3%}
.homePage{position:relative}
.material-icons.info::before{content:"info"} .material-icons.favorite_border::before{content:"favorite_border"}
.material-icons.star::before{content:"star"} .material-icons.fiber_manual_record::before{content:"fiber_manual_record"}
/* Banner: imita le impostazioni predefinite di Media Bar Enhanced (solo per questa anteprima) */
#slides-container{position:absolute;top:0;left:0;width:100%;height:90vh;overflow:hidden;z-index:1}
.slide{position:absolute;inset:0}
.backdrop-container{position:absolute;inset:0;overflow:hidden;border-radius:5px;
-webkit-mask-image:linear-gradient(to top,transparent 2%,rgba(0,0,0,.5) 6%,#000 8%);
mask-image:linear-gradient(to top,transparent 2%,rgba(0,0,0,.5) 6%,#000 8%)}
.backdrop{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center 20%}
.backdrop-overlay{position:absolute;inset:0;background:rgba(0,0,0,.2)}
.gradient-overlay{position:absolute;inset:0;z-index:4;
background:linear-gradient(130deg,rgba(29,29,29,.65) 10%,rgba(29,29,29,.35) 30%,rgba(29,29,29,0) 100%)}
.logo-container{position:relative;z-index:5;top:15vh;left:4vw;width:40%;height:35%;display:flex;align-items:center}
.logo-title-fallback{color:#fff;font-size:3rem;font-weight:700;line-height:1.15;text-shadow:0 2px 8px rgba(0,0,0,.6)}
.plot-container{position:absolute;top:calc(50% + 8vh);left:4vw;width:90%;height:15%;z-index:5;color:#fff}
.plot{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}
.info-container{position:absolute;top:50%;left:4vw;z-index:5;color:#fff;display:flex}
.misc-info,.genre{font-family:"Archivo Narrow",sans-serif;display:flex;align-items:center;gap:10px}
.star-rating-container{display:flex;align-items:center;gap:.2em}.community-rating-star{color:#f2b01e;font-size:1.3em}
.separator-icon{font-size:10px;color:aquamarine}
.age-rating{background:rgba(255,255,255,.8);color:#000;border-radius:5px;padding:0 .4em;font-weight:600}
.genre{position:absolute;top:calc(50% + 4vh);left:4vw;z-index:5;color:#fff}
.button-container{position:absolute;top:calc(50% + 17vh);left:4vw;display:flex;gap:15px;z-index:5}
.play-button{display:inline-flex;align-items:center;gap:.3em;padding:8px 16px;font-size:18px;background:#fff;
color:#000;border-radius:8px;font-family:"Archivo Narrow",sans-serif}
.detail-button,.favorite-button{width:44px;height:44px;border-radius:50%;background:#fff;color:#000;
display:inline-flex;align-items:center;justify-content:center}
.favorite-button{color:red}
#slides-container .detail-button{border-radius:50%;padding:0}
.play-button::before,.detail-button::before,.favorite-button::before{font-family:"Material Icons";font-size:22px;
font-weight:600;-webkit-font-feature-settings:"liga";font-feature-settings:"liga"}
.play-button::before{content:"play_arrow"}.detail-button::before{content:"info_outline"}
.favorite-button::before{content:"favorite_border"}
.dots-container{position:absolute;top:calc(50% + 18vh);right:3%;z-index:5;display:flex;align-items:center}
.dot{display:inline-block;width:.5em;height:.5em;margin:0 5px;background:#cecece99;border-radius:50%}
.dot.active{background:#fff;transform:scale(1.7)}
.homeSectionsContainer{position:relative;top:65vh;z-index:6;padding-bottom:65vh}
.verticalSection{margin-bottom:1.6em}
.sectionTitleContainer{display:flex;align-items:center}
.sectionTitleTextButton{display:flex;align-items:center;gap:.2em}
.sectionTitle{margin:.4em 0;font-size:1.3em;font-weight:400}
.emby-scroller{overflow:hidden;padding-left:3.3%}
.itemsContainer{display:flex}
.overflowPortraitCard{width:12.2vw;min-width:120px}
.overflowBackdropCard{width:22vw;min-width:220px}
.cardPadder-overflowBackdrop{padding-bottom:56.25%}
.cardBox{margin:.6em}
.cardScalable{position:relative}
.cardPadder-overflowPortrait{padding-bottom:150%}
.cardImageContainer{position:absolute;inset:0;background-size:cover;background-position:center;
border-radius:.2em;display:block}
.cardIndicators{position:absolute;top:.3em;right:.3em}
.countIndicator,.playedIndicator{background:#00a4dc;color:#fff;border-radius:50%;min-width:1.7em;height:1.7em;
display:flex;align-items:center;justify-content:center;font-size:.85em}
.playedIndicator .material-icons{font-size:1.2em}
.innerCardFooter{position:absolute;left:0;right:0;bottom:0}
.itemProgressBar{height:.28em;background:rgba(0,0,0,.4);overflow:hidden;border-radius:0 0 .2em .2em}
.itemProgressBarForeground{height:100%;background:#00a4dc}
.cardOverlayContainer{position:absolute;inset:0;background:rgba(0,0,0,.5);opacity:0;transition:opacity .2s;
border-radius:.2em;display:flex;align-items:center;justify-content:center}
.card:hover .cardOverlayContainer{opacity:1}
.cardOverlayFab-primary{background:rgba(0,0,0,.6);border-radius:50%;padding:.5em;color:#fff}
.cardFooter{padding:.3em .3em .5em}
.cardText{padding:.06em .5em;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;font-size:.92em}
.cardTextCentered{text-align:center}
.cardText-secondary{opacity:.6}
.itemBackdrop{height:40vh;background-size:cover;background-position:center;position:relative}
.layout-desktop .detailRibbon{position:relative;margin-top:-7.2em;min-height:7.2em;display:flex;
align-items:center;padding-left:32.45vw;z-index:2}
.detailImageContainer{position:absolute;left:3.3%;top:-2em;width:20vw;max-width:260px}
.detailImageContainer .card{width:100%}
.detailImageContainer .cardBox{margin:0}
.infoWrapper{flex:1;min-width:0}
.itemName{margin:.2em 0;font-size:2.1em;font-weight:600;color:#fff}
.itemMiscInfo{display:flex;gap:1.1em;align-items:center;font-size:.95em}
.mediaInfoOfficialRating{border:1px solid rgba(255,255,255,.6);padding:0 .35em;border-radius:.1em}
.mainDetailButtons{display:flex;align-items:center}
.detailButton{display:flex;align-items:center;padding:.7em .85em;border-radius:.2em}
.detailButton-content{display:flex;align-items:center}
.detailButton-icon{font-size:1.6em}
.detailPagePrimaryContent{padding-left:32.45vw;padding-top:1.5em}
.overview{max-width:52em;margin:0 0 1.5em;line-height:1.5}
.detailPagePrimaryContent .emby-scroller{padding-left:0}
.detailPagePrimaryContent .sectionTitleContainer{padding-left:0}
"""

SAGEFIN_EXTRA = ""

SHELL = """<!DOCTYPE html>
<html lang="it" class="layout-desktop">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Sagefin — anteprima del tema per Jellyfin</title>
<meta name="claude:search" content="Anteprima di Sagefin, un tema CSS scuro per il media server Jellyfin con accento verde salvia. Mostra la home in stile piattaforma di streaming, con un banner in evidenza, Continua a guardare e una riga per libreria, e la pagina di un titolo con fondale sfumato e pulsante Riproduci. Un interruttore confronta il tema con quello Dark predefinito di Jellyfin. Poster astratti e titoli inventati.">
{fonts}
<style>{base}</style>
<style id="sagefin">{sagefin}{sagefin_extra}</style>
<style>
.preview-bar{{position:fixed;right:1rem;bottom:1rem;z-index:100;display:flex;gap:.5rem;
font:600 13px/1 system-ui,sans-serif;background:#000c;padding:.5rem;border-radius:999px;
box-shadow:0 6px 24px #0008}}
.preview-bar button{{color:#ddd;padding:.55rem .9rem;border-radius:999px}}
.preview-bar button[aria-pressed="true"]{{background:#eef2ef;color:#0c0e0d}}
.preview-bar button:focus-visible{{outline:2px solid #8fae8b;outline-offset:2px}}
[hidden]{{display:none!important}}
</style>
</head>
<body>
<div id="home">{home}</div>
<div id="details" hidden>{details}</div>
<nav class="preview-bar" aria-label="Anteprima">
<button data-view="home" aria-pressed="true">Home</button>
<button data-view="details" aria-pressed="false">Pagina del titolo</button>
<button data-theme aria-pressed="true">Tema Sagefin</button>
</nav>
<script>
const views=document.querySelectorAll("[data-view]"), theme=document.querySelector("[data-theme]");
views.forEach(b=>b.addEventListener("click",()=>{{
  views.forEach(v=>{{v.setAttribute("aria-pressed",v===b);document.getElementById(v.dataset.view).hidden=v!==b;}});
  window.scrollTo(0,0);
}}));
theme.addEventListener("click",()=>{{
  const on=theme.getAttribute("aria-pressed")!=="true";
  theme.setAttribute("aria-pressed",on); document.getElementById("sagefin").disabled=!on;
  theme.textContent=on?"Tema Sagefin":"Tema Dark di Jellyfin";
}});
// Come headroom.js in Jellyfin: headroom--top in cima alla pagina, headroom--not-top dopo
const onScroll=()=>document.querySelectorAll(".skinHeader").forEach(h=>{{
  const top=window.scrollY<10; h.classList.toggle("headroom--top",top); h.classList.toggle("headroom--not-top",!top);
}});
addEventListener("scroll",onScroll,{{passive:true}});
const q=new URLSearchParams(location.search);
if(q.get("view")==="details") views[1].click();
if(q.get("theme")==="dark") theme.click();
</script>
</body>
</html>
"""

CDN_FONTS = ('<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/material-icons@1.13.14/iconfont/'
             'material-icons.css">')


def local_fonts(d):
    faces = "".join(
        f'@font-face{{font-family:"Lato";font-weight:{w};src:url("file://{d}/lato-latin-{w}-normal.woff2")}}'
        for w in (400, 700, 900))
    faces += f'@font-face{{font-family:"Material Icons";src:url("file://{d}/material-icons.woff2")}}'
    return f"<style>{faces}</style>"


def main():
    sagefin = (ROOT / "sagefin.css").read_text()
    fonts = CDN_FONTS
    if "--fonts" in sys.argv:
        d = pathlib.Path(sys.argv[sys.argv.index("--fonts") + 1]).resolve()
        fonts = local_fonts(d)
        sagefin = "\n".join(ln for ln in sagefin.splitlines() if not ln.startswith("@import"))
    out = SHELL.format(fonts=fonts, base=BASE, sagefin=sagefin, sagefin_extra=SAGEFIN_EXTRA,
                       home=home(), details=details())
    dest = ROOT / "preview" / "index.html"
    dest.parent.mkdir(exist_ok=True)
    dest.write_text(out)
    print(dest, f"{len(out) // 1024} KB")


if __name__ == "__main__":
    main()
