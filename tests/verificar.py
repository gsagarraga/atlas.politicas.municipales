"""Validación estructural del catálogo. No consulta los sitios externos."""
import json
from pathlib import Path
from urllib.parse import urlsplit

page = (Path(__file__).resolve().parents[1]/'index.html').read_text(encoding='utf-8')
items = json.JSONDecoder().raw_decode(page.split('const POLICIES = ',1)[1])[0]
seen = set()
for item in items:
    key = item['id']
    url = urlsplit(item['fuenteUrl'])
    if not key or key in seen or not item['titulo'].strip():
        raise ValueError('Identificador o título inválido', key)
    if url.scheme not in ('http','https') or not url.hostname:
        raise ValueError('Revisar URL', key)
    if item['evidencia']['nivel'] not in ('alta','media','baja','sin-evaluacion'):
        raise ValueError('Revisar evidencia', key)
    seen.add(key)
if not seen:
    raise ValueError('Catálogo vacío')
print(len(seen), 'fichas verificadas')
