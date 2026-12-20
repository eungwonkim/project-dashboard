#!/usr/bin/env python3
"""project-dashboard 빌드: starter.html + config.json + data.json -> 완성 HTML

사용:
  python3 build.py --config config.json --data data.json --out dash.html
       [--fragment]          # kewportal 등 다른 페이지 안에 넣을 조각(<style>+본문+<script>)만
       [--no-font]           # Pretendard 글꼴(약 400KB) 빼기 → 시스템 글꼴
       [--forbid 단어 ...]   # 결과물에 있으면 실패(실명·회사명 유출 검사)
       [--template 경로]     # 프로젝트에서 고친 starter를 쓸 때
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
ASSETS = os.path.join(HERE, "..", "assets")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--config", required=True)
    ap.add_argument("--data", required=True)
    ap.add_argument("--out", required=True)
    ap.add_argument("--template", default=os.path.join(ASSETS, "starter.html"))
    ap.add_argument("--fragment", action="store_true")
    ap.add_argument("--no-font", action="store_true")
    ap.add_argument("--forbid", nargs="*", default=[])
    a = ap.parse_args()

    cfg = json.load(open(a.config, encoding="utf-8"))
    data = json.load(open(a.data, encoding="utf-8"))
    if not isinstance(data, list):
        sys.exit("data.json은 행(객체)의 배열이어야 합니다")

    # 설정의 필드 이름이 실제 데이터에 있는지 확인
    keys = set().union(*[set(r) for r in data]) if data else set()
    for role, col in (cfg.get("fields") or {}).items():
        if col and col not in keys:
            sys.exit(f"fields.{role} = '{col}' 열이 데이터에 없습니다 (있는 열: {', '.join(sorted(keys))})")

    h = open(a.template, encoding="utf-8").read()
    font = "" if a.no_font else open(os.path.join(ASSETS, "font-face.css"), encoding="utf-8").read()
    js = lambda o: json.dumps(o, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    h = (h.replace("/*@TITLE@*/", cfg.get("title", "Dashboard"))
          .replace("/*@FONTFACE@*/", font)
          .replace("/*@CONFIG@*/{}", js(cfg))
          .replace("/*@DATA@*/[]", js(data)))

    if a.fragment:
        style = re.search(r"<style>.*?</style>", h, re.S).group(0)
        body = re.search(r"<body>(.*)</body>", h, re.S).group(1)
        h = style + "\n" + body

    check = h.replace(font, "") if font else h  # 글꼴 base64 속 우연한 일치는 제외
    bad = [w for w in a.forbid if w and w in check]
    if bad:
        sys.exit("금지 단어가 결과물에 있습니다: " + ", ".join(bad))

    open(a.out, "w", encoding="utf-8").write(h)
    print(f"{a.out}  {len(h):,} bytes  · 행 {len(data)} · 글꼴 {'없음' if a.no_font else '포함'}{' · 조각' if a.fragment else ''}")


if __name__ == "__main__":
    main()
