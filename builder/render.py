from __future__ import annotations

import hashlib
import os
import re
from typing import Any
from urllib.parse import urlsplit

import jinja2
from markupsafe import Markup

SITE = "mattebaughman.com"
LINK = re.compile(r"""\b(href|src)\s*=\s*(["'])(.*?)\2""", re.IGNORECASE)


def build_templates(
    build: str,
    *,
    templates: str,
    **kwargs: Any,
) -> None:
    if not os.path.isdir(build):
        raise OSError(f"{build} is not a directory")

    env = jinja2.Environment(
        loader=jinja2.FileSystemLoader(templates),
        autoescape=jinja2.select_autoescape(),
    )

    def embed(name: str) -> Markup:
        with open(os.path.join(build, name)) as f:
            return Markup(f.read())

    env.globals["embed"] = embed

    print("rendering index...")
    index = version_links(render_index(env, **kwargs), build)
    for name in sorted(os.listdir(build)):
        if name.endswith((".css", ".js")):
            text = embed(name)
            if not text.strip() or text not in index:
                raise ValueError(f"{name} is empty or missing from the page")
    index_file = os.path.join(build, "index.html")
    with open(index_file, "w") as f:
        f.write(index)
    print(f"wrote index to {index_file}.")


def render_index(env: jinja2.Environment, **kwargs: Any) -> str:
    template = env.get_template("index.html")

    return template.render(**kwargs)


def version_links(html: str, build: str) -> str:
    """Tag links to local files with a hash of the file's contents.

    Cloudflare and browsers keep files for hours after a deploy, so a changed
    file needs a new address. Styles and scripts must be embedded in the page
    instead, because an old copy of either one can break the layout.
    """

    def tag(match: re.Match[str]) -> str:
        attribute, _, link = match.groups()
        url = urlsplit(link)
        name = url.path.lstrip("/")
        external = (url.scheme or url.netloc) and url.netloc != SITE
        if external or not name:
            return match.group(0)
        if name.endswith((".css", ".js")):
            raise ValueError(f'use {{{{ embed("{name}") }}}} for {link}')
        if url.query:
            raise ValueError(f"remove ?{url.query} from {link}")
        with open(os.path.join(build, name), "rb") as f:
            digest = hashlib.sha256(f.read()).hexdigest()[:10]
        fragment = f"#{url.fragment}" if url.fragment else ""
        return f'{attribute}="{name}?v={digest}{fragment}"'

    return LINK.sub(tag, html)
