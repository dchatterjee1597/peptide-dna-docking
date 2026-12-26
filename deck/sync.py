"""Refresh the offline deck after regenerating the audit results."""
import json
from pathlib import Path
import re

page = Path(__file__).with_name('index.html')
root = page.parent.parent
records = {k: json.loads((root/v).read_text()) for k,v in
           [('summary','results/summary.json'),('rows','examples/segments.json'),
            ('scores','examples/wt-scores.json')]}
assert len(records['scores']) == 100
assert all(records['summary']['poses'][k+'-1']['count'] == records['summary']['poses'][k+'-2']['count'] for k in ('WT','M1','M2'))
content = page.read_text(encoding='utf8')
updated, count = re.subn('(<script id="records" type="application/json">).*?(</script>)',
                        lambda m:m[1]+json.dumps(records).replace('<',r'\u003c')+m[2],content)
assert count==1
page.write_text(updated,encoding='utf8',newline='\n')
