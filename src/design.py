"""サイトのスタイル定義(ライト/ダーク対応)。"""

CSS = """
:root{
  --bg:#f5f8fc;--surface:#fff;--fg:#17212b;--mut:#5a6b7d;--line:#e2e9f1;
  --pri:#1a56db;--pri-d:#1244b3;--pri-soft:#e8effd;--neutral-bg:#eceff3;--neutral-fg:#46535f;
  --money:#b4113f;--money-bg:#ffe4ea;--area-bg:#e3f5ea;--area-fg:#117a3e;--urg:#c2410c;--urg-bg:#ffe8d6;--soon:#8a6100;--soon-bg:#fff3c4;
  --shadow:0 1px 2px rgba(16,40,70,.06),0 4px 14px rgba(16,40,70,.05);
  --hero1:#4d6788;--hero2:#3a5070;
}
@media(prefers-color-scheme:dark){:root{
  --bg:#0f141a;--surface:#171e26;--fg:#e8edf2;--mut:#b4c1cd;--line:#28323d;
  --pri:#6aa6ff;--pri-d:#8dbbff;--pri-soft:#1b2a44;--neutral-bg:#252e38;--neutral-fg:#b4c0cc;
  --money:#ff9db5;--money-bg:#4a1a28;--area-bg:#16301f;--area-fg:#6fdc99;--urg:#ffa45c;--urg-bg:#3d2812;--soon:#f0cf6a;--soon-bg:#392f10;
  --shadow:none;--hero1:#2c3f5c;--hero2:#1f2e45;
}}
*{box-sizing:border-box}
:root{color-scheme:light dark}
::placeholder{color:var(--mut);opacity:1}
select option{background:var(--surface);color:var(--fg)}
html{-webkit-text-size-adjust:100%}
body{margin:0;background:var(--bg);color:var(--fg);
  font:17px/1.8 "Hiragino Sans","Hiragino Kaku Gothic ProN","Yu Gothic UI","Meiryo",system-ui,sans-serif}
a{color:var(--pri)}
a:focus-visible,button:focus-visible,input:focus-visible,select:focus-visible{outline:3px solid var(--pri);outline-offset:2px}
.w{max-width:960px;margin:0 auto;padding:0 18px}

/* ヘッダー */
.site-h{position:sticky;top:0;z-index:20;background:var(--surface);border-bottom:1px solid var(--line)}
.site-h .w{display:flex;align-items:center;justify-content:space-between;gap:12px;min-height:56px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:var(--fg);font-weight:800;font-size:1.05rem}
.brand i{display:grid;place-items:center;width:32px;height:32px;border-radius:9px;color:#fff;font-style:normal;font-size:.95rem;
  background:linear-gradient(135deg,var(--hero1),var(--hero2))}
.nav{display:flex;gap:4px}
.nav a{padding:8px 12px;border-radius:8px;text-decoration:none;color:var(--fg);font-size:.92rem;font-weight:600}
.nav a:hover{background:var(--pri-soft);color:var(--pri)}

/* ヒーロー */
.hero{background:linear-gradient(135deg,var(--hero1),var(--hero2));color:#fff;padding:14px 0 44px}
.hero h1{margin:0 0 4px;font-size:1.3rem;line-height:1.4;letter-spacing:.01em}
.hero p{margin:0;font-size:.86rem}
.stats{display:grid;grid-template-columns:repeat(4,1fr);gap:8px;margin-top:10px}
@media(max-width:719px){.hero p{display:none}.stats{gap:6px}.stat{padding:4px 7px}.stat b{font-size:1.05rem}.stat span{font-size:.68rem;line-height:1.3;display:block}}
.stat{background:rgba(255,255,255,.18);border-radius:10px;padding:4px 12px}
.stat b{display:block;font-size:1.1rem;line-height:1.3}
.stat span{font-size:.78rem}

/* 検索パネル */
.panel{background:var(--surface);border:1px solid var(--line);border-radius:16px;box-shadow:var(--shadow);
  padding:14px;margin:-30px 0 16px;position:relative}
.row{display:flex;flex-wrap:wrap;gap:10px}
.fld{flex:1 1 220px;min-width:0}
input[type=search],select{width:100%;font:inherit;font-size:1rem;min-height:46px;padding:8px 12px;border:1px solid var(--line);
  border-radius:10px;background:var(--bg);color:var(--fg)}
.chips{display:flex;flex-wrap:wrap;gap:8px;margin-top:12px;align-items:center}
.chip{font:inherit;font-size:.9rem;font-weight:600;min-height:40px;padding:6px 14px;border-radius:99px;cursor:pointer;
  border:1px solid var(--line);background:var(--surface);color:var(--fg)}
.chip[aria-pressed=true]{background:var(--pri);border-color:var(--pri);color:#fff}
.count{margin:6px 2px 14px;color:var(--mut);font-size:.92rem}
.count b{color:var(--fg);font-size:1.05rem}

/* カード */
.list{display:grid;gap:14px}
.card{display:block;background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:16px 18px;
  text-decoration:none;color:var(--fg);box-shadow:var(--shadow);transition:transform .12s,border-color .12s}
.card:hover{border-color:var(--pri);transform:translateY(-1px)}
.badges{display:flex;flex-wrap:wrap;gap:6px;margin-bottom:6px}
.tag{display:inline-block;border-radius:99px;padding:1px 10px;font-size:.78rem;font-weight:700;background:var(--area-bg);color:var(--area-fg)}
.tag.urg{background:var(--urg-bg);color:var(--urg)}
.tag.soon{background:var(--soon-bg);color:var(--soon)}
.card h3{margin:0 0 10px;font-size:1.04rem;line-height:1.55;font-weight:700}
.kv{display:flex;flex-wrap:wrap;gap:6px 22px;border-top:1px dashed var(--line);padding-top:10px}
.kv div{font-size:.8rem;color:var(--mut);line-height:1.5}
.kv b{display:block;font-size:1.02rem;color:var(--fg)}
.kv .amt b:not(.na){color:var(--money);background:var(--money-bg);width:fit-content;padding:0 9px;border-radius:7px;font-weight:800}
.na{color:var(--mut)!important;font-weight:500!important;font-size:.95rem!important}
.na small{display:block;font-size:.72rem;font-weight:400;line-height:1.4}
.empty{padding:28px;text-align:center;color:var(--mut)}

/* 詳細 */
.crumb{font-size:.85rem;color:var(--mut);margin:18px 0 6px}
.crumb a{color:var(--mut)}
h1.t{font-size:1.5rem;line-height:1.5;margin:6px 0 12px}
.facts{display:grid;grid-template-columns:repeat(2,1fr);gap:10px;margin:16px 0}
@media(min-width:720px){.facts{grid-template-columns:repeat(4,1fr)}}
.fact{background:var(--surface);border:1px solid var(--line);border-radius:12px;padding:12px 14px}
.fact span{display:block;font-size:.78rem;color:var(--mut)}
.fact b{font-size:1.12rem;line-height:1.5}
.fact.hi b:not(.na){display:inline-block;color:var(--money);background:var(--money-bg);padding:0 10px;border-radius:7px;font-weight:800}
.fact.urg b{color:var(--urg)}
.cta{display:flex;flex-wrap:wrap;gap:10px;margin:14px 0 6px}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:50px;padding:10px 24px;border-radius:12px;
  background:var(--pri);color:#fff;text-decoration:none;font-weight:800;font-size:1rem}
.btn:hover{background:var(--pri-d)}
.btn.sub{background:var(--surface);color:var(--pri);border:1px solid var(--pri)}
.box{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:4px 18px 14px;margin:18px 0}
h2{font-size:1.15rem;margin:1.6rem 0 .6rem;padding-left:10px;border-left:4px solid var(--pri);line-height:1.5}
.box h2{margin-top:1.1rem}
table{width:100%;border-collapse:collapse}
th,td{border-bottom:1px solid var(--line);padding:11px 6px;text-align:left;vertical-align:top;font-size:.95rem}
th{width:8.5em;color:var(--mut);font-weight:600}
tr:last-child th,tr:last-child td{border-bottom:0}
.meta{color:var(--mut);font-size:.85rem}
.note{background:var(--pri-soft);border-radius:12px;padding:12px 16px;font-size:.88rem;margin:1.6rem 0;line-height:1.7}
.ai{background:var(--pri-soft);border-radius:12px;padding:12px 16px;margin:14px 0}
.ai p{margin:.2rem 0}

/* 目的別・地域別リンク */
.topics{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:6px 18px 16px;margin:28px 0}
.topics h2{margin-top:1rem}
.tl{display:flex;flex-wrap:wrap;gap:8px}
.tl a{display:inline-block;padding:6px 14px;border-radius:99px;border:1px solid var(--line);text-decoration:none;font-size:.92rem;font-weight:600;color:var(--fg)}
.tl a:hover{border-color:var(--pri);color:var(--pri)}
.tl small{color:var(--mut);font-weight:400}
.prose h2{margin-top:1.8rem}
.prose ol,.prose ul{padding-left:1.4em}
/* 本文系ページ */
.prose{background:var(--surface);border:1px solid var(--line);border-radius:14px;padding:6px 20px 20px;margin:20px 0}

footer{margin-top:44px;padding:26px 0 90px;border-top:1px solid var(--line);color:var(--mut);font-size:.84rem;background:var(--surface)}
footer a{color:var(--mut)}

/* スマホ: 詳細ページの固定ボタン */
.sticky{display:none}
@media(max-width:719px){
  body{font-size:16.5px}
  .hero h1{font-size:1.15rem}
  .nav a{padding:8px 9px;font-size:.85rem}
  .sticky{display:block;position:fixed;left:0;right:0;bottom:0;padding:10px 14px calc(10px + env(safe-area-inset-bottom));
    background:var(--surface);border-top:1px solid var(--line);z-index:30}
  .sticky .btn,.cta .btn{width:100%}
}
@media(prefers-reduced-motion:reduce){*{transition:none!important}}
"""
