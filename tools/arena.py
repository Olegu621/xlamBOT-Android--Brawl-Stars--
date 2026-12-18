"""Shared, static first screen for both languages. No client-side language redirects."""

ICONS = {
    'tg': '<path fill="currentColor" stroke="none" d="M21.92 4.12c.33-1.42-.66-1.95-1.85-1.49L2.41 9.46c-1.21.47-1.2 1.18-.21 1.5l4.53 1.42L17.6 5.54c.51-.31.97-.14.59.19l-8.8 7.94-.32 4.79c.47 0 .68-.21.94-.46l2.26-2.2 4.7 3.46c.87.48 1.5.23 1.72-.8z"/>',
    'world': '<circle cx="12" cy="12" r="9.5"/><ellipse cx="12" cy="12" rx="4" ry="9.5"/><path d="M3 12h18"/>',
    'menu': '<path d="M3 6h18M3 12h18M3 18h18"/>',
    'download': '<path d="M12 2v13m-5-5 5 5 5-5M4 15v4a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-4"/>',
    'play': '<path d="M6 4.9Q6 2 8.8 3.6L21 11q1.6 1 0 2L8.8 20.4Q6 22 6 19Z" fill="currentColor" stroke="none"/>',
    'android': '<path d="m5 3 3 5m11-5-3 5" stroke-width="1.5"/><path fill="currentColor" stroke="none" fill-rule="evenodd" d="M.6 18a11.4 11.4 0 1 1 22.8 0zM6 13a1.15 1.15 0 1 0 2.3 0A1.15 1.15 0 1 0 6 13M15.7 13a1.15 1.15 0 1 0 2.3 0 1.15 1.15 0 1 0-2.3 0"/>',
    'close': '<path d="M6 6l12 12M6 18 18 6"/>',
}


def icon(name):
    return f'<svg class="symbol" aria-hidden="true" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">{ICONS[name]}</svg>'


def arena(version, apk, en=False):
    def tr(ru, english):
        return english if en else ru

    root = '../' if en else ''
    items = [
        ('#features', tr('Возможности', 'Features')),
        ('#setup', tr('Как запустить', 'Setup')),
        (tr('#plans', '#plus'), 'Plus'),
        (tr('guide/', '../guide/'), tr('Гайды', 'Guides (RU)')),
        (tr('#help', '#support'), tr('FAQ', 'Support')),
    ]
    links = ''.join(f'<a href="{url}">{label}</a>' for url, label in items)
    features = [
        (tr('#styles', '#free'), tr('3 стиля игры', '3 play styles'), tr('От тактики до агрессии', 'Tactics to aggression')),
        (tr('guide-gameplay/', '#free'), 'AutoAim', tr('Огонь на упреждение', 'Leads moving targets')),
        (tr('features/', '#free'), tr('Автоманс', 'AutoDodge'), tr('Уклонение от атак', 'Avoids incoming fire')),
        (tr('#plus-features', '#plus'), tr('Ускорение', 'Fast reaction'), tr('Быстрая реакция в Plus', 'Available with Plus')),
    ]
    perks = ''.join(f'<a href="{url}"><i class="loot loot-{i}" aria-hidden="true"></i><span><b>{name}</b><small>{caption}</small></span></a>' for i, (url, name, caption) in enumerate(features))
    notes = tr('updates/#', '#') + 'v' + version.replace('.', '')
    return f"""<a class="skip" href="#main">{tr('К содержимому','Skip to content')}</a>
<header class="bar shell">
  <a class="signature" href="{root or '#'}" aria-label="xlamBOT"><img width="42" height="42" alt="" src="{root}assets/mark.svg">xlamBOT</a>
  <nav class="full-nav" aria-label="{tr('Главное меню','Main navigation')}">{links}</nav>
  <div class="bar-end">
    <a class="language" href="{tr('en/', '../')}" aria-label="{tr('English','Русский')}">{icon('world')}{tr('EN','RU')}</a>
    <a class="channel" href="https://t.me/xlamModz" aria-label="Telegram">{icon('tg')}<span>Telegram</span></a>
    <details class="mobile-menu"><summary aria-label="{tr('Меню','Menu')}">{icon('menu')}{icon('close')}</summary><nav>{links}</nav></details>
  </div>
</header>
<main id="main">
<section class="arena shell" aria-labelledby="hero-title">
  <picture class="canvas" aria-hidden="true">
    <source media="(max-width: 600px)" srcset="{root}assets/arena-small.webp">
    <img src="{root}assets/arena.webp" width="1536" height="1024" fetchpriority="high" alt="">
  </picture>
  <div class="pitch">
    <a class="patch" href="{notes}"><i></i>{tr('Стабильная версия','Stable release')} <span data-version>{version}</span> <span aria-hidden="true">↗</span></a>
    <h1 id="hero-title"><span class="sr-only">xlamBOT — </span><span>Brawl Stars</span> <em>{tr('на автопилоте','on autopilot')}</em></h1>
    <p>{tr('Выбери бойца и стиль игры. xlamBOT сам двигается, уклоняется и атакует прямо на твоём Android.', 'Pick a brawler and a play style. xlamBOT handles movement, dodging and attacks on your Android device.')}</p>
    <div class="moves">
      <a class="action hot" data-apk href="{apk}">{icon('download')}{tr('Скачать APK','Download APK')}</a>
      <a class="action" data-watch href="{root}assets/gameplay.mp4">{icon('play')}{tr('Смотреть бой','Watch gameplay')}</a>
    </div>
    <div class="compat">{icon('android')}Android 8+ <i></i>{tr('Без root','No root')}<i></i>{tr('Бесплатно','Free')}</div>
  </div>
</section>
<nav class="perks shell" id="features" aria-label="{tr('Возможности xlamBOT','xlamBOT features')}">{perks}</nav>"""


def english_page(html, version, apk, content):
    head = html.split('<body>', 1)[0].replace('</head>', '<link rel="stylesheet" href="../arena.css"><script defer src="../arena.js"></script></head>')
    footer = html[html.index('<div class="guide-bottom">'):].replace('</main>', '</div></main>')
    video = """<dialog id="video-dialog" aria-labelledby="video-title">
    <div class="dialog-top"><h2 id="video-title">xlamBOT gameplay</h2>
    <button class="close-video" type="button" aria-label="Close video">✕</button></div>
    <video id="game-video" controls playsinline preload="none" poster="../assets/video-cover.webp" src="../assets/gameplay.mp4"></video>
    <p>Gameplay recording without sound. <a href="../assets/gameplay.mp4">Open video ↗</a></p></dialog>"""
    return (head + '<body class="launch">' + arena(version, apk, True)
            + '<div class="wrap guide-page english">' + content + footer.replace('</body>', video + '</body>'))
