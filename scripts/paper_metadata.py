# SPDX-License-Identifier: Apache-2.0
"""Parse canonical paper metadata without conflating authors and profile links."""
import re

PROFILE = re.compile(r'\[([^\[\]\n]+)\]\((https://[^\s)]+)\)')

def parse_metadata(text):
    """Return title, [(author, [(platform, URL), ...]), ...], date, category.

    Authors are separated by semicolons; each may have a parenthesized
    list of independently linked public platform labels. The category
    is explicitly supplied by the manuscript, never inferred from code.
    """
    lines = text.splitlines()
    if len(lines) < 3 or not lines[0].startswith('# ') or not lines[0][2:].strip():
        raise ValueError('Paper needs a Markdown H1 title')
    fields = [v.strip() for v in lines[2].rsplit('|', 2)]
    if len(fields) != 3 or not all(fields):
        raise ValueError('Expected authors | date | publication category')
    author_text, date, category = fields
    authors = []
    for group in author_text.split(';'):
        m = re.fullmatch(r'([^()[\];]+?)(?:\s*\((.*)\))?', group.strip())
        if not m or not m.group(1).strip():
            raise ValueError('Expected Author (linked platform labels)')
        name, profiles = m.groups()
        links = []
        if profiles is not None:
            for part in profiles.split(' · '):
                link = PROFILE.fullmatch(part.strip())
                if not link:
                    raise ValueError('Malformed profile link')
                links.append(link.groups())
            if len({label for label, _ in links}) != len(links):
                raise ValueError('Duplicate platform label for author')
        authors.append((name.strip(), links))
    if len({name for name, _ in authors}) != len(authors):
        raise ValueError('Duplicate author identity')
    return lines[0][2:].strip(), authors, date, category
