"""Парсер Apple Safari Webarchive файлов с лабораторными работами.

Извлекает HTML из binary plist, рендерит в markdown с эвристикой
заголовков по CSS-классам, сохраняет встроенные ресурсы (PNG/PDF) в
extracted/images/<lab_slug>/.
"""

import plistlib
import re
from pathlib import Path

from bs4 import BeautifulSoup, Tag

ROOT = Path(__file__).parent
EXTRACTED = ROOT / "extracted"

SLUG_MAP = {
    "Laboratornaya rabota N1.1": "lab_1_1",
    "Laboratornaya rabota N1.2": "lab_1_2",
    "Laboratornyiy praktikum N5.1": "lab_5_1",
    "Laboratornyiy praktikum N6": "lab_6",
    "Laboratornyiy praktikum N7": "lab_7",
    "Laboratornyiy praktikum N8": "lab_8",
}

MIME_TO_EXT = {
    "image/png": ".png",
    "image/jpeg": ".jpg",
    "image/jpg": ".jpg",
    "image/gif": ".gif",
    "image/svg+xml": ".svg",
    "application/pdf": ".pdf",
}


def parse_webarchive(path: Path):
    with path.open("rb") as f:
        plist = plistlib.load(f)
    main = plist["WebMainResource"]
    encoding = main.get("WebResourceTextEncodingName", "UTF-8")
    html = main["WebResourceData"].decode(encoding, errors="replace")
    subs = plist.get("WebSubresources", []) or []
    return html, subs


def slug_for(stem: str) -> str:
    if stem in SLUG_MAP:
        return SLUG_MAP[stem]
    return re.sub(r"[^a-z0-9]+", "_", stem.lower()).strip("_")


def parse_class_styles(html: str) -> dict:
    """Распарсить инлайновые блоки <style>: class -> {prop: value}."""
    styles: dict[str, dict] = {}
    single = re.compile(r"\.([a-zA-Z0-9_-]+)\s*\{([^}]*)\}")
    triple = re.compile(r"\.([a-zA-Z0-9_-]+)\.\1\.\1\s*\{([^}]*)\}")

    def parse_decl(body: str) -> dict:
        d = {}
        for prop in body.split(";"):
            if ":" in prop:
                k, v = prop.split(":", 1)
                d[k.strip()] = v.strip()
        return d

    for cls, body in single.findall(html):
        if cls not in styles:
            styles[cls] = parse_decl(body)
    for cls, body in triple.findall(html):
        styles[cls] = {**styles.get(cls, {}), **parse_decl(body)}
    return styles


def get_class_attrs(node: Tag, styles: dict) -> dict:
    cls_list = node.get("class") or []
    if isinstance(cls_list, str):
        cls_list = cls_list.split()
    merged: dict = {}
    for c in cls_list:
        merged.update(styles.get(c, {}))
    return merged


def has_bold_text(node: Tag, styles: dict) -> bool:
    for s in node.find_all("span"):
        if get_class_attrs(s, styles).get("font-weight") == "bold":
            return True
    return False


def max_font_size(node: Tag, styles: dict) -> int:
    best = 0
    for s in node.find_all("span"):
        fs = get_class_attrs(s, styles).get("font-size", "0")
        m = re.match(r"\d+", fs)
        if m:
            best = max(best, int(m.group()))
    own = get_class_attrs(node, styles).get("font-size", "0")
    m = re.match(r"\d+", own)
    if m:
        best = max(best, int(m.group()))
    return best


def extract_image_map(html: str, subs: list, lab_slug: str, images_dir: Path) -> dict:
    """Сохраняет встроенные ресурсы в порядке появления <img> в HTML."""
    soup = BeautifulSoup(html, "html.parser")
    img_urls: list[str] = []
    for img in soup.find_all("img"):
        src = img.get("src")
        if src:
            img_urls.append(src)

    sub_by_url = {s.get("WebResourceURL"): s for s in subs if s.get("WebResourceURL")}

    images_dir.mkdir(parents=True, exist_ok=True)
    url_to_rel: dict[str, str] = {}
    seen_urls: dict[str, str] = {}
    counter = 0

    for url in img_urls:
        if url in seen_urls:
            url_to_rel[url] = seen_urls[url]
            continue
        sub = sub_by_url.get(url)
        if not sub:
            continue
        mime = sub.get("WebResourceMIMEType", "")
        ext = MIME_TO_EXT.get(mime, ".bin")
        counter += 1
        filename = f"{lab_slug}_img_{counter:02d}{ext}"
        out = images_dir / filename
        out.write_bytes(sub["WebResourceData"])
        rel = f"images/{lab_slug}/{filename}"
        url_to_rel[url] = rel
        seen_urls[url] = rel

    manifest = images_dir / "_manifest.txt"
    manifest.write_text(
        "\n".join(f"{url}\t{rel}" for url, rel in seen_urls.items()),
        encoding="utf-8",
    )
    return url_to_rel


def html_to_markdown(html: str, image_map: dict) -> str:
    html_clean = html.replace("\xa0", " ").replace("&nbsp;", " ")
    soup = BeautifulSoup(html_clean, "html.parser")

    for tag in soup.find_all(["style", "script", "meta", "head"]):
        tag.decompose()

    styles = parse_class_styles(html)
    body = soup.body or soup

    blocks = body.find_all(["p", "div"])
    leaf_blocks = [b for b in blocks if not b.find(["p", "div"])]

    out: list[str] = []
    for node in leaf_blocks:
        attrs = get_class_attrs(node, styles)
        text_align = attrs.get("text-align", "")

        text = node.get_text("").rstrip()
        imgs_in_node = node.find_all("img")

        if not text and not imgs_in_node:
            continue

        prefix = ""
        if text and text_align == "center" and has_bold_text(node, styles):
            mfs = max_font_size(node, styles)
            if mfs >= 18:
                prefix = "# "
            elif mfs >= 14:
                prefix = "## "
            else:
                prefix = "### "
            text = text.strip()

        if text:
            out.append(f"{prefix}{text}")

        for img in imgs_in_node:
            src = img.get("src", "")
            rel = image_map.get(src, src)
            out.append("")
            out.append(f"![]({rel})")
            out.append("")

        out.append("")

    result = "\n".join(out)
    result = re.sub(r"\n{3,}", "\n\n", result)
    return result.strip() + "\n"


def process_one(webarchive_path: Path, out_root: Path) -> None:
    stem = webarchive_path.name.replace(".docx.webarchive", "")
    slug = slug_for(stem)
    print(f"[*] {webarchive_path.name} -> {slug}")

    html, subs = parse_webarchive(webarchive_path)

    images_dir = out_root / "images" / slug
    image_map = extract_image_map(html, subs, slug, images_dir)
    print(f"    Картинок: {len(set(image_map.values()))}")

    md = html_to_markdown(html, image_map)
    out_md = out_root / f"{slug}.md"
    out_md.write_text(md, encoding="utf-8")
    print(f"    Markdown: {out_md.name} ({out_md.stat().st_size:,} байт)")


def main() -> None:
    EXTRACTED.mkdir(exist_ok=True)
    files = sorted(ROOT.glob("*.docx.webarchive"))
    print(f"Найдено webarchive: {len(files)}")
    for f in files:
        process_one(f, EXTRACTED)
    print("Готово.")


if __name__ == "__main__":
    main()
