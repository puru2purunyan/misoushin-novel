#!/usr/bin/env python3
from pathlib import Path
import html, re

root = Path(__file__).parent
story = (root / "story.txt").read_text(encoding="utf-8")
sections = []
for part in re.split(r"^## ", story, flags=re.M):
    part = part.strip()
    if not part:
        continue
    lines = part.splitlines()
    title = lines[0].strip()
    paras = [p.strip() for p in "\n".join(lines[1:]).split("\n\n") if p.strip()]
    sections.append((title, paras))

chars = len("".join(story.split()))
minutes = max(1, round(chars / 550))

SCENES = [
    ("もし僕が死んだら、次に君を好きになる男を疑ってほしい", "scene-phone", "兄は、殺されたんです"),
    ("次に恋をする男は、もう決まった？", "scene-bar", "窓の外から、誰かが見ていた"),
    ("最後のページだけ、白紙だった", "scene-photobook", "最後のページは、白紙だった"),
    ("約束のような、温かい触れ方だった", "scene-lodge", "星屑荘の夜"),
    ("星より先に、君を見つけた", "scene-ring", "星より先に、君を見つけた"),
    ("蓮だった。赤いマフラーを巻いていた", "scene-confrontation", "赤いマフラーの男"),
    ("透は栞を抱きしめた", "scene-final", "新しい恋は、ここから始まる"),
]
CHARACTERS = [
    ("char-shiori", "藤堂 栞", "とうどう しおり・29歳", "主人公。亡き人の未送信メッセージを届ける仕事をしている。三年前、恋人の蒼が雪の高原で姿を消した。"),
    ("char-so", "一ノ瀬 蒼", "いちのせ そう・31歳", "写真家。栞の恋人。クリスマスイブの夜、白嶺高原で失踪した。"),
    ("char-toru", "久遠 透", "くおん とおる・34歳", "弁護士。蒼の親友で、大学時代からの知り合い。栞を静かに支える。"),
    ("char-mio", "一ノ瀬 澪", "いちのせ みお・26歳", "看護師。蒼の妹。兄の帰りを信じ続けている。"),
    ("char-ren", "榊 蓮", "さかき れん・30歳", "栞の同僚。デジタル遺品の復旧を担当し、いつも穏やかに支えてくれる。"),
    ("char-kei", "桐生 景", "きりゅう けい・38歳", "編集者。蒼の写真集を担当していた。蒼の秘密を知る人物。"),
    ("char-asako", "真壁 朝子", "まかべ あさこ・67歳", "山小屋「星屑荘」の主人。蒼を最後に見かけた一人。"),
    ("char-fuyuko", "真白 冬子", "ましろ ふゆこ・52歳", "未送信堂の社長。栞を拾い、仕事を教えてくれた恩人。"),
]

# ふりがな（名前と難しい言葉だけ）。FURIGANA=False にすると元に戻る。
FURIGANA = True
RUBY_NAMES = {
    "藤堂栞": "とうどうしおり", "一ノ瀬蒼": "いちのせそう", "久遠透": "くおんとおる",
    "一ノ瀬澪": "いちのせみお", "榊蓮": "さかきれん", "桐生景": "きりゅうけい",
    "真壁朝子": "まかべあさこ", "真白冬子": "ましろふゆこ",
    "栞": "しおり", "蒼": "そう", "澪": "みお", "蓮": "れん", "透": "とおる", "景": "けい", "朝子": "あさこ", "冬子": "ふゆこ",
}
RUBY_WORDS = {'光景': 'こうけい', 
    "未送信堂": "みそうしんどう", "未送信": "みそうしん", "星屑荘": "ほしくずそう",
    "白嶺高原": "しらねこうげん", "展望台": "てんぼうだい", "写真集": "しゃしんしゅう",
    "下書き": "したがき", "遺骨": "いこつ", "遺品": "いひん", "嫉妬": "しっと",
    "偽造": "ぎぞう", "復旧": "ふっきゅう", "対峙": "たいじ", "逮捕": "たいほ",
    "失踪": "しっそう", "吹雪": "ふぶき", "雪原": "せつげん", "手すり": "てすり",
    "指輪": "ゆびわ", "婚約": "こんやく", "弁護士": "べんごし", "編集者": "へんしゅうしゃ",
    "同僚": "どうりょう", "山小屋": "やまごや", "既読": "きどく", "弔": "とむら",
}
def add_ruby(text, seen_names, seen_words, all_names=False):
    if not FURIGANA:
        return text
    out = []
    i = 0
    terms = sorted({**RUBY_WORDS, **RUBY_NAMES}.items(), key=lambda kv: -len(kv[0]))
    while i < len(text):
        for term, reading in terms:
            if text.startswith(term, i):
                seen = seen_names if term in RUBY_NAMES else seen_words
                if term not in seen or (all_names and term in RUBY_NAMES):
                    seen.add(term)
                    out.append(f"<ruby>{term}<rt>{reading}</rt></ruby>")
                else:
                    out.append(term)
                i += len(term)
                break
        else:
            out.append(text[i])
            i += 1
    return "".join(out)

characters_html = "".join(
    f'<article class="char-card"><img src="images/{img}.webp?v=4" alt="{name}の顔イラスト" loading="eager">'
    f'<div class="char-name">{name}</div><div class="char-read">{read}</div>'
    f'<p class="char-desc">{add_ruby(desc, set(), set(), all_names=True)}</p></article>'
    for img, name, read, desc in CHARACTERS
)
characters_overlay_html = "".join(
    f'<article class="overlay-card"><img src="images/{img}.webp?v=4" alt="{name}の顔イラスト" loading="lazy">'
    f'<div class="char-name">{name}</div><div class="char-read">{read}</div>'
    f'<p class="char-desc">{add_ruby(desc, set(), set(), all_names=True)}</p></article>'
    for img, name, read, desc in CHARACTERS
)

body = []
seen_words = set()
menu = ['<button class="menu-item" data-target="cover">午前零時の未送信（表紙）</button>',
        '<button class="menu-item" data-target="characters">登場人物</button>']
used_scenes = set()
for i, (title, paras) in enumerate(sections, 1):
    cid = f"ch{i}"
    menu.append(f'<button class="menu-item" data-target="{cid}">{html.escape(title)}</button>')
    body.append(f'<h2 id="{cid}">{html.escape(title)}</h2>')
    seen_names = set()
    for p in paras:
        cls = ' class="dialogue"' if p.startswith(("「", "『")) else ""
        body.append(f"<p{cls}>{add_ruby(html.escape(p), seen_names, seen_words, all_names=not cls)}</p>")
        for anchor, img, caption in SCENES:
            if anchor in p and img not in used_scenes:
                used_scenes.add(img)
                body.append(
                    f'<figure class="scene"><img src="images/{img}.webp?v=4" alt="{caption}" loading="lazy">'
                    f'<figcaption>{caption}</figcaption></figure>'
                )

page = f"""<!DOCTYPE html>
<html lang="ja">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#000000">
<meta name="color-scheme" content="dark">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">
<title>午前零時の未送信</title>
<meta name="description" content="亡き人の未送信メッセージを届ける栞のもとに、三年前に失踪した恋人のスマートフォンが届いた。下書きには『次に君を好きになる男を疑ってほしい』とあった。スマホ縦書き・左スクロールで読む小説。">
<meta property="og:title" content="午前零時の未送信">
<meta property="og:description" content="次に君を好きになる男を疑ってほしい。そいつが、僕を殺したからだ――。">
<meta property="og:type" content="website">
<meta property="og:url" content="https://puru2purunyan.github.io/misoushin-novel/">
<meta property="og:image" content="https://puru2purunyan.github.io/misoushin-novel/images/scene-cover.webp?v=2">
<style>
  :root {{ --fs: 18px; color-scheme: dark; }}
  * {{ box-sizing: border-box; -webkit-tap-highlight-color: transparent; }}
  html, body {{ margin:0; padding:0; background:#000; color:#fff; height:100%; overscroll-behavior:none; }}
  body {{ font-family:"Hiragino Mincho ProN","YuMincho","Yu Mincho","Noto Serif JP",serif; overflow:hidden; }}
  header {{
    height:52px; display:flex; align-items:center; gap:10px;
    padding: env(safe-area-inset-top) 14px 0;
    border-bottom:1px solid #262626; background:#000;
    font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;
  }}
  header .book-title {{ font-size:14px; font-weight:700; letter-spacing:.08em; white-space:nowrap; }}
  header .now {{ font-size:12px; color:#aaa; white-space:nowrap; overflow:hidden; text-overflow:ellipsis; flex:1; }}
  header button, footer button {{
    background:#111; color:#fff; border:1px solid #333; border-radius:999px;
    padding:7px 11px; font-size:13px; white-space:nowrap; cursor:pointer; font-family:inherit;
  }}
  header button:active, footer button:active {{ background:#2a2a2a; }}
  #reader {{
    writing-mode: vertical-rl;
    text-orientation: mixed;
    height: calc(100dvh - 52px - 46px);
    width:100%;
    overflow-x:auto; overflow-y:hidden;
    padding: 30px 26px 26px;
    font-size: var(--fs);
    line-height: 2.05;
    letter-spacing: .045em;
    scrollbar-width:none;
    -webkit-overflow-scrolling: touch;
  }}
  #reader::-webkit-scrollbar {{ display:none; }}
  #reader p {{ margin:0 0 0 .85em; text-indent:1em; }}
  #reader p.dialogue {{ text-indent:0; }}
  #reader h2 {{
    font-size:1.42em; font-weight:700; letter-spacing:.14em;
    margin:0 2.4em 0 1.5em; line-height:1.7;
  }}
  .cover-title {{
    font-size:2.25em; font-weight:700; letter-spacing:.2em; line-height:1.65;
    margin:0 .4em 0 .8em;
  }}
  .cover-sub {{ font-size:.92em; letter-spacing:.32em; color:#ddd; margin:0 0 0 1.6em; }}
  .cover-copy {{ color:#e8e8e8; margin:0 0 0 .85em; text-indent:0; }}
  .cover-meta {{ color:#999; font-size:.78em; letter-spacing:.12em; margin:0 0 0 2em; text-indent:0; font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans",sans-serif; }}
  .hint {{ color:#bbb; font-size:.82em; margin:0 0 0 .85em; text-indent:0; }}
  .end-note {{ color:#ccc; margin:0 2em 0 .85em; text-indent:0; }}
  .sequel {{
    writing-mode: horizontal-tb;
    width: min(86vw, 400px);
    height: calc(100dvh - 52px - 46px - 64px);
    margin: 0 2.2em 0 1.6em;
    border:1px solid #2c2c2c; border-radius:18px;
    background:linear-gradient(180deg,#101623 0%,#05070d 55%,#000 100%);
    overflow:hidden; display:flex; flex-direction:column;
    font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;
  }}
  .sequel img {{ width:100%; height:38%; flex:none; object-fit:cover; display:block; }}
  .sequel-body {{ padding:16px 20px 18px; min-height:0; text-align:center; display:flex; flex-direction:column; align-items:center; flex:1; }}
  .sequel-label {{ color:#9db4d8; font-size:11px; letter-spacing:.42em; margin-bottom:7px; }}
  .sequel-title {{ font-size:24px; font-weight:700; letter-spacing:.14em; line-height:1.5; font-family:"Hiragino Mincho ProN","Yu Mincho",serif; }}
  .sequel-copy {{ color:#d8d8d8; font-size:13.5px; line-height:1.8; margin:10px 0 0; text-indent:0 !important; }}
  .sequel-quote {{ color:#fff; font-size:14.5px; line-height:1.8; margin:9px 0 0; text-indent:0 !important; font-family:"Hiragino Mincho ProN","Yu Mincho",serif; }}
  .sequel-link {{
    margin-top:auto; display:inline-block; color:#000; background:#fff;
    text-decoration:none; font-size:16px; font-weight:700; letter-spacing:.08em;
    padding:12px 32px; border-radius:999px; flex:none;
  }}
  .sequel-link:active {{ background:#cfd8ea; }}
  ruby rt {{ font-size:.5em; color:#b9c6de; letter-spacing:0; }}
  .scene {{
    writing-mode: horizontal-tb;
    width: min(88vw, 560px);
    height: calc(100dvh - 52px - 46px - 56px);
    margin: 0 1.6em 0 1.2em;
    position: relative;
    flex: none;
  }}
  .scene img {{
    width:100%; height:100%; object-fit:cover; display:block;
    border-radius:14px; border:1px solid #2a2a2a; background:#111;
  }}
  .scene figcaption {{
    position:absolute; left:0; right:0; bottom:0;
    padding:34px 18px 14px; text-align:center;
    font-size:15px; letter-spacing:.14em; color:#fff;
    background:linear-gradient(transparent, rgba(0,0,0,.82));
    border-radius:0 0 14px 14px;
    font-family:"Hiragino Mincho ProN","YuMincho","Noto Serif JP",serif;
  }}
  .characters-title {{
    font-size:1.42em; font-weight:700; letter-spacing:.18em;
    margin:0 2.2em 0 1.2em; line-height:1.7;
  }}
  .char-card {{
    writing-mode: horizontal-tb;
    width: min(80vw, 330px);
    height: calc(100dvh - 52px - 46px - 56px);
    margin: 0 .9em 0 0;
    padding: 6px 4px;
    flex: none;
    display:flex; flex-direction:column; justify-content:center;
    font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;
  }}
  .char-card img {{
    width:100%; aspect-ratio: 1 / 1; object-fit:cover; display:block;
    border-radius:14px; border:1px solid #2a2a2a; background:#111;
  }}
  .char-name {{ font-size:21px; font-weight:700; letter-spacing:.1em; margin:16px 2px 2px; }}
  .char-read {{ font-size:12px; color:#aaa; letter-spacing:.08em; margin:0 2px 10px; }}
  .char-desc {{ font-size:14.5px; line-height:1.85; color:#e8e8e8; margin:0 2px; text-indent:0 !important; }}
  footer {{
    height:46px; display:flex; align-items:center; gap:8px;
    padding:0 14px env(safe-area-inset-bottom);
    border-top:1px solid #262626; background:#000;
    font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;
  }}
  #progress-wrap {{ flex:1; height:3px; background:#262626; border-radius:99px; overflow:hidden; }}
  #progress {{ height:100%; width:0%; background:#fff; border-radius:99px; transition:width .15s linear; }}
  #percent {{ font-size:12px; color:#aaa; min-width:38px; text-align:right; }}
  #menu {{
    position:fixed; inset:0; background:rgba(0,0,0,.97); z-index:20;
    display:none; overflow-y:auto; padding:22px 20px 40px;
    font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;
  }}
  #menu.open {{ display:block; }}
  #menu h3 {{ margin:6px 0 4px; font-size:20px; letter-spacing:.06em; }}
  #menu .menu-sub {{ color:#999; font-size:13px; margin:0 0 20px; line-height:1.7; }}
  .menu-item {{
    display:block; width:100%; text-align:left; background:none; color:#fff;
    border:none; border-bottom:1px solid #222; padding:15px 4px;
    font-size:16px; cursor:pointer; font-family:inherit;
  }}
  .menu-item:active {{ background:#1a1a1a; }}
  .menu-tools {{ display:flex; flex-wrap:wrap; gap:10px; margin:24px 0 8px; }}
  .menu-tools button {{
    background:#111; color:#fff; border:1px solid #333; border-radius:999px;
    padding:10px 16px; font-size:14px; cursor:pointer; font-family:inherit;
  }}
  #characters-overlay {{
    position:fixed; inset:0; background:rgba(0,0,0,.98); z-index:25;
    display:none; overflow-y:auto;
    padding: calc(env(safe-area-inset-top) + 16px) 16px calc(env(safe-area-inset-bottom) + 28px);
    font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans","Noto Sans JP",sans-serif;
  }}
  #characters-overlay.open {{ display:block; }}
  .overlay-head {{
    display:flex; align-items:center; justify-content:space-between;
    max-width:640px; margin:0 auto 6px;
  }}
  .overlay-head h3 {{ margin:0; font-size:20px; letter-spacing:.1em; }}
  .overlay-head button, .overlay-close-bottom button {{
    background:#111; color:#fff; border:1px solid #333; border-radius:999px;
    padding:9px 16px; font-size:14px; cursor:pointer; font-family:inherit;
  }}
  .overlay-sub {{ color:#999; font-size:13px; max-width:640px; margin:0 auto 16px; line-height:1.7; }}
  .overlay-grid {{
    display:grid; grid-template-columns:1fr 1fr; gap:18px 14px;
    max-width:640px; margin:0 auto;
  }}
  .overlay-card img {{
    width:100%; aspect-ratio:1/1; object-fit:cover; display:block;
    border-radius:12px; border:1px solid #2a2a2a; background:#111;
  }}
  .overlay-card .char-name {{ font-size:17px; margin:10px 2px 1px; }}
  .overlay-card .char-read {{ font-size:11px; margin-bottom:6px; }}
  .overlay-card .char-desc {{ font-size:13px; line-height:1.75; }}
  .overlay-close-bottom {{ text-align:center; margin:26px auto 0; }}
  #toast {{
    position:fixed; left:50%; bottom:64px; transform:translateX(-50%) translateY(16px);
    background:#fff; color:#000; padding:10px 18px; border-radius:999px;
    font-size:13px; font-family:-apple-system,BlinkMacSystemFont,"Hiragino Sans",sans-serif;
    opacity:0; pointer-events:none; transition:.25s; z-index:30; white-space:nowrap;
  }}
  #toast.show {{ opacity:1; transform:translateX(-50%) translateY(0); }}
  @media (min-width:700px) {{
    :root {{ --fs: 19px; }}
    #reader {{ padding:44px 8vw 36px; }}
  }}
</style>
</head>
<body>
<header>
  <div class="book-title">午前零時の未送信</div>
  <div class="now" id="now">表紙</div>
  <button id="open-characters" type="button">登場人物</button>
</header>

<main id="reader" aria-label="小説本文">
  <div class="cover-title" id="cover">午前零時の未送信</div>
  <figure class="scene"><img src="images/scene-cover.webp?v=2" fetchpriority="high" alt="雪の展望台で星空を見上げる栞"></figure>
  <p class="cover-copy">亡き人の未送信メッセージを届ける仕事をしている<ruby>栞<rt>しおり</rt></ruby>のもとに、三年前に失踪した恋人のスマートフォンが届いた。</p>
  <p class="cover-copy">下書きには、こう書かれていた。</p>
  <p class="cover-copy">「次に君を好きになる男を疑ってほしい。そいつが、僕を殺したからだ」</p>
  <p class="cover-copy">過去の愛と、今芽生える恋。真実は、雪の展望台に眠っていた。</p>
  <p class="hint">← 左へスクロールして読み進めてください。画面の左側をタップしても進みます。</p>
  <p class="cover-meta">全{len(sections)}節・約{chars:,}字・読了目安{minutes}分</p>
  <h2 class="characters-title" id="characters">登場人物</h2>
  {characters_html}
  {''.join(body)}
  <section class="sequel" aria-label="続編">
    <img src="https://puru2purunyan.github.io/henshin-novel/images/scene-cover.webp?v=2" fetchpriority="high" alt="雪の病院の屋上でスマートフォンを見つめる澪">
    <div class="sequel-body">
      <div class="sequel-label">続編</div>
      <div class="sequel-title">午前零時の返信</div>
      <p class="sequel-copy">主人公は、看護師の<ruby>一ノ瀬澪<rt>いちのせみお</rt></ruby>。亡くなった兄の番号へ送り続けたメッセージに、ある夜、午前零時に返信が来た。</p>
      <p class="sequel-quote">「ごめん、遅くなった。澪、元気か」</p>
      <a class="sequel-link" href="https://puru2purunyan.github.io/henshin-novel/?v=12&openExternalBrowser=1">続編を読む →</a>
    </div>
  </section>
</main>

<footer>
  <button id="open-menu" type="button">目次</button>
  <button id="back" type="button">戻る →</button>
  <div id="progress-wrap"><div id="progress"></div></div>
  <div id="percent">0%</div>
  <button id="next" type="button">← 次へ</button>
</footer>

<nav id="menu" aria-label="目次">
  <h3>目次</h3>
  <p class="menu-sub">午前零時の未送信<br>読みたい章をタップしてください。読んだ場所は、この端末に自動で保存されます。</p>
  {''.join(menu)}
  <div class="menu-tools">
    <button id="font-small" type="button">文字を小さく</button>
    <button id="font-large" type="button">文字を大きく</button>
    <button id="share" type="button">共有する</button>
    <button id="restart" type="button">最初から読む</button>
    <button id="close-menu" type="button">閉じる</button>
  </div>
</nav>
<section id="characters-overlay" aria-label="登場人物">
  <div class="overlay-head"><h3>登場人物</h3><button id="close-characters" type="button">閉じる</button></div>
  <p class="overlay-sub">閉じると、読んでいた場所に戻ります。</p>
  <div class="overlay-grid">{characters_overlay_html}</div>
  <div class="overlay-close-bottom"><button id="close-characters-bottom" type="button">読んでいた場所に戻る</button></div>
</section>
<div id="toast"></div>

<script>
const reader = document.getElementById('reader');
const progress = document.getElementById('progress');
const percent = document.getElementById('percent');
const now = document.getElementById('now');
const menu = document.getElementById('menu');
const toast = document.getElementById('toast');
const chapters = [...document.querySelectorAll('#reader h2')];
let positiveModel = false;
let saveTimer = null;

function maxScroll() {{ return Math.max(1, reader.scrollWidth - reader.clientWidth); }}
function ratio() {{
  const max = maxScroll();
  const x = reader.scrollLeft;
  const r = positiveModel ? (max - x) / max : (-x) / max;
  return Math.min(1, Math.max(0, r));
}}
function setRatio(r) {{
  const max = maxScroll();
  reader.scrollLeft = positiveModel ? (1 - r) * max : -r * max;
}}
function showToast(text) {{
  toast.textContent = text;
  toast.classList.add('show');
  setTimeout(() => toast.classList.remove('show'), 2200);
}}
function update() {{
  const r = ratio();
  progress.style.width = (r * 100).toFixed(1) + '%';
  percent.textContent = Math.round(r * 100) + '%';
  let current = '表紙';
  for (const h of chapters) {{
    if (h.getBoundingClientRect().right > window.innerWidth * 0.55) current = h.textContent;
  }}
  now.textContent = current;
  clearTimeout(saveTimer);
  saveTimer = setTimeout(() => localStorage.setItem('misoushin-ratio', String(r)), 250);
}}
function advance(dir) {{
  reader.scrollBy({{ left: dir * reader.clientWidth * 0.88, behavior: 'smooth' }});
}}

document.getElementById('next').addEventListener('click', () => advance(-1));
document.getElementById('back').addEventListener('click', () => advance(1));
document.getElementById('open-menu').addEventListener('click', () => menu.classList.add('open'));
const charactersOverlay = document.getElementById('characters-overlay');
document.getElementById('open-characters').addEventListener('click', () => charactersOverlay.classList.add('open'));
document.getElementById('close-characters').addEventListener('click', () => charactersOverlay.classList.remove('open'));
document.getElementById('close-characters-bottom').addEventListener('click', () => charactersOverlay.classList.remove('open'));
document.getElementById('close-menu').addEventListener('click', () => menu.classList.remove('open'));
document.querySelectorAll('.menu-item').forEach(btn => {{
  btn.addEventListener('click', () => {{
    menu.classList.remove('open');
    document.getElementById(btn.dataset.target)
      .scrollIntoView({{ behavior:'smooth', block:'start', inline:'nearest' }});
  }});
}});
document.getElementById('restart').addEventListener('click', () => {{
  menu.classList.remove('open');
  setRatio(0);
  showToast('最初に戻りました');
}});
function changeFont(delta) {{
  const r = ratio();
  const current = parseFloat(getComputedStyle(document.documentElement).getPropertyValue('--fs')) || 18;
  const next = Math.min(24, Math.max(15, current + delta));
  document.documentElement.style.setProperty('--fs', next + 'px');
  localStorage.setItem('misoushin-font', String(next));
  requestAnimationFrame(() => {{ setRatio(r); update(); }});
}}
document.getElementById('font-small').addEventListener('click', () => changeFont(-1));
document.getElementById('font-large').addEventListener('click', () => changeFont(1));
document.getElementById('share').addEventListener('click', async () => {{
  const data = {{ title:'午前零時の未送信', text:'『午前零時の未送信』', url:location.href.split('?')[0] + '?openExternalBrowser=1' }};
  try {{
    if (navigator.share) await navigator.share(data);
    else {{ await navigator.clipboard.writeText(data.url); showToast('リンクをコピーしました'); }}
  }} catch (e) {{}}
}});

let touchX = null, touchY = null, moved = false;
reader.addEventListener('touchstart', e => {{
  touchX = e.touches[0].clientX; touchY = e.touches[0].clientY; moved = false;
}}, {{ passive:true }});
reader.addEventListener('touchmove', e => {{
  if (touchX === null) return;
  if (Math.abs(e.touches[0].clientX - touchX) > 12 || Math.abs(e.touches[0].clientY - touchY) > 12) moved = true;
}}, {{ passive:true }});
reader.addEventListener('click', e => {{
  if (moved) return;
  const x = e.clientX / window.innerWidth;
  if (x < 0.32) advance(-1);
  else if (x > 0.72) advance(1);
}});
reader.addEventListener('wheel', e => {{
  if (Math.abs(e.deltaY) > Math.abs(e.deltaX)) {{
    e.preventDefault();
    reader.scrollLeft -= e.deltaY;
  }}
}}, {{ passive:false }});
window.addEventListener('keydown', e => {{
  if (e.key === 'ArrowLeft' || e.key === ' ') {{ e.preventDefault(); advance(-1); }}
  if (e.key === 'ArrowRight') {{ e.preventDefault(); advance(1); }}
}});
reader.addEventListener('scroll', update, {{ passive:true }});
window.addEventListener('resize', update);

const savedFont = parseFloat(localStorage.getItem('misoushin-font'));
if (savedFont) document.documentElement.style.setProperty('--fs', savedFont + 'px');
requestAnimationFrame(() => {{
  positiveModel = reader.scrollLeft > maxScroll() / 2;
  const saved = parseFloat(localStorage.getItem('misoushin-ratio'));
  if (saved > 0.01 && saved < 0.995) {{
    setRatio(saved);
    showToast('前回の続きから開きました');
  }}
  update();
}});
</script>
</body>
</html>
"""
(root / "index.html").write_text(page, encoding="utf-8")
print(f"sections={len(sections)} chars={chars} minutes={minutes} html={len(page)}")
