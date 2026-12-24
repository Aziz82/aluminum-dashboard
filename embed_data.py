#!/usr/bin/env python3
"""Refresh the embedded fallback copy in index.html from data.json.
Usage: python3 embed_data.py [site_dir]   (default: ../site next to this script)"""
import json, os, re, sys

site = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'site')
index, data = os.path.join(site, 'index.html'), os.path.join(site, 'data.json')
with open(data, encoding='utf-8') as f:
    d = json.load(f)
# "<" is escaped so that no string in the data can close the <script> block.
blob = json.dumps(d, ensure_ascii=False, separators=(',', ':')).replace('<', '\\u003c').replace('\u2028', '\\u2028').replace('\u2029', '\\u2029')
with open(index, encoding='utf-8') as f:
    html = f.read()
new, n = re.subn(r'(<script id="embedded-data" type="application/json">).*?(</script>)',
                 lambda m: m.group(1) + blob + m.group(2), html, count=1, flags=re.S)
if n != 1:
    sys.exit('embed_data: embedded-data block not found in ' + index)
tmp = index + '.tmp'
with open(tmp, 'w', encoding='utf-8') as f:
    f.write(new)
os.replace(tmp, index)
print('embedded data as_of %s (%d bytes) into %s' % (d['meta']['as_of'], len(blob), index))
