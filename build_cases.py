"""케이스 MD(portfolio-cases/) → 사이트 케이스 페이지(cases/*.html)로 바꿔요.
실행: python3 build_cases.py
"""
import re
from pathlib import Path
import markdown

ROOT = Path(__file__).parent
SRC = ROOT / "content"

CASES = [
    {
        "md": "케이스1_위를봐요.md", "out": "look-up.html", "chap": "1장", "anchor": "ch1",
        "meta": ["1차 프로젝트", "개인", "2026 관광 데이터 활용 공모전 출품", "MVP 프로토타입"],
        "cover": ("lookup-cover.jpg", "위를봐요 실제 화면 · 첫 화면, 홈, 발견"),
        "gallery": [
            ("lookup-shot-today.jpg", "홈 · 오늘의 관찰 적합도와 낮 · 밤 관찰 시간, 밤 모드", ""),
            ("lookup-shot-trail.jpg", "발견 · 두루누비 생태 관찰 트레일과 낮-밤 패키지 예시", ""),
        ],
    },
    {
        "md": "케이스2_산넘어산.md", "out": "sanneomeosan.html", "chap": "2장", "anchor": "ch2",
        "meta": ["2차 프로젝트", "개인", "마케팅 케이스", "온라인 남산 · 서울로"],
        "cover": ("sanneomeosan-chars.jpg", "산넘어산 여행자와 날다람쥐 밤주먹"),
        "gallery": [
            ("sanneomeosan-donkatsu.jpg", "남산둘레길 · 돈가스 모자를 쓴 여행자", ""),
            ("sanneomeosan-library.jpg", "남산도서관 · 창가 자리에서 책 읽기", ""),
            ("sanneomeosan-dogwalk.jpg", "남산 너머의 길 · 안내견과 함께 보도를 걸어요", ""),
            ("sanneomeosan-cablecar.jpg", "남산케이블카 · 순간 담기", ""),
        ],
    },
    {
        "md": "그밖의_내만내쓰시리즈.md", "out": "naemannaesseu.html", "chap": "부록", "anchor": "appendix",
        "meta": ["그 밖의 프로젝트", "개인", "마케팅 케이스", "필노트 · 할망수첩 · R=VD 저금통"],
        "cover": ("naemannaesseu-hal.jpg", "할망수첩 소개 이미지"),
        "gallery": [
            ("naemannaesseu-pil.jpg", "필노트 대표 이미지 · 다이어리 · 캘린더 · 식단일지를 하나로!", ""),
            ("naemannaesseu-pil-f1.jpg", "필노트 기능 · 할 일은 시간만 적으면 정리돼요", ""),
            ("naemannaesseu-hal-f1.jpg", "할망수첩 기능 · 영감은 한 줄로 포착", ""),
            ("naemannaesseu-hal-f3.jpg", "할망수첩 기능 · 흥했나 망했나, 결산하기", ""),
            ("naemannaesseu-rvd-f1.jpg", "R=VD 저금통 기능 · 오늘의 소원, 딱 하나 저금", ""),
            ("naemannaesseu-rvd-f2.jpg", "R=VD 저금통 기능 · 금화가 쌓이는 유리병 저축장", ""),
        ],
    }
]

TEMPLATE = """<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title} · 이채로운 × 이필</title>
<meta property="og:type" content="article">
<meta property="og:title" content="{title} · 이채로운 × 이필">
<meta property="og:description" content="Feel &amp; Fill · {chap}">
<meta property="og:url" content="https://feelfill.github.io/portfolio/cases/{out}">
<meta property="og:image" content="https://feelfill.github.io/portfolio/assets/img/og-cover.jpg">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="../assets/book.css">
<link rel="stylesheet" href="../assets/case.css">
</head>
<body class="case-page">
<header class="hd">
  <a class="logo" href="../index.html"><span class="mk">이채로운 <i class="x">×</i> 이필</span><small>1인 창작자</small></a>
  <a class="hd-toc" href="../index.html#toc">목차</a>
</header>
<main class="case">
  <article class="sheet">
    <p class="ch-run"><span>Feel &amp; Fill</span><span>{chap}</span></p>
    <a class="back" href="../index.html#{anchor}">← 책으로 돌아가기</a>
    <span class="ch-no">{chap}</span>
    <h1>{h1}</h1>
    <div class="meta">{meta}</div>
    {cover}
    <nav class="toc" aria-label="이 장의 차례">{toc}</nav>
    <div class="prose">
{body}
    </div>
  </article>
</main>
<footer class="case-foot">© 이채로운 × 이필 · 선넘어선 · Feel &amp; Fill</footer>
</body>
</html>
"""


def todo(html):
    # `[확인 필요 ...]` 코드 표기를 눈에 띄는 '빈칸' 표시로
    html = re.sub(r"<code>\[(확인 필요[^<\]]*|직접 작성[^<\]]*|등록 주소 확인 필요[^<\]]*)\]</code>",
                  lambda m: f'<span class="todo">{m.group(1)}</span>', html)
    return html


def autolink(html):
    return re.sub(r'(?<!["=>])(https?://[^\s<)]+)', r'<a href="\1" target="_blank" rel="noopener">\1</a>', html)


def build(c):
    text = (SRC / c["md"]).read_text(encoding="utf-8")
    lines = text.splitlines()
    title = lines[0].lstrip("# ").split(". ", 1)[-1]
    body_md = "\n".join(lines[1:])
    # 머리말 인용(> 로 시작하는 첫 블록)은 메타 칩으로 대신해서 지워요
    body_md = re.sub(r"^\s*(>.*\n)+", "", body_md, count=1)
    # 목록 · 표 앞에 빈 줄이 없으면 Markdown이 문단으로 붙여 버려서 빈 줄을 넣어요
    fixed = []
    for ln in body_md.splitlines():
        if fixed and fixed[-1].strip() and ((ln.startswith("- ") and not fixed[-1].lstrip().startswith("- ")) or (ln.startswith("|") and not fixed[-1].startswith("|"))):
            fixed.append("")
        fixed.append(ln)
    body_md = "\n".join(fixed)
    html = markdown.markdown(body_md, extensions=["tables", "sane_lists", "nl2br"])
    html = todo(autolink(html))
    # h2에 id를 달고 목차를 만들어요
    toc = []
    def h2(m):
        t = m.group(1)
        i = f"s{len(toc) + 1}"
        short = re.sub(r"^\d+\.\s*", "", re.sub(r"<[^>]+>", "", re.sub(r'<span class="todo">.*?</span>', "", t))).split(" — ")[0].strip()
        toc.append(f'<a href="#{i}">{short}</a>')
        return f'<h2 id="{i}">{t}</h2>'
    html = re.sub(r"<h2>(.*?)</h2>", h2, html)
    gallery = '<div class="gallery">' + "".join(
        f'<figure class="{w}"><span class="tape t1" aria-hidden="true"></span><img src="../assets/img/{f}" alt="{cap}"><figcaption>{cap}</figcaption></figure>'
        for f, cap, w in c["gallery"]) + "</div>"
    # '결과' 구역 끝(배운 점 앞)에 실제 화면을 넣어요
    html = re.sub(r'(<h2 id="s\d+">\d+\. 배운 점)', '<h3>실제 화면</h3>' + gallery + r"\1", html, count=1)
    cover = ""
    if c["cover"]:
        f, alt = c["cover"]
        cover = f'<figure class="case-cover"><span class="tape t1" aria-hidden="true"></span><span class="tape t2" aria-hidden="true"></span><img src="../assets/img/{f}" alt="{alt}"></figure>'
    meta = "".join(f"<span>{m}</span>" for m in c["meta"])
    out = TEMPLATE.format(title=title.replace(" // ", " "), h1=(title.replace(" // ", '<span class="h1-sub">') + "</span>") if " // " in title else title, meta=meta, cover=cover, toc="".join(toc), body=html, chap=c["chap"], anchor=c["anchor"], out=c["out"])
    (ROOT / "cases" / c["out"]).write_text(out, encoding="utf-8")
    print("ok", c["out"], len(toc), "구역")


for c in CASES:
    build(c)
