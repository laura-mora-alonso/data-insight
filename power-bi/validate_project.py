"""Check consistency of the embedded model data, visual references and CSV."""
import csv, json, re
from pathlib import Path
root=Path(__file__).parent
repo=root.parent
with (repo/'sales.csv').open(encoding='utf-8') as f:
    source=[(r['month'],r['region'],r['category'],int(r['units']),int(r['price']),int(r['cost'])) for r in csv.DictReader(f)]
table=(root/'DataInsight.SemanticModel/definition/tables/Sales.tmdl').read_text(encoding='utf-8')
embedded=[(a,b,c,int(d),int(e),int(f)) for a,b,c,d,e,f in re.findall(r'\{"([^"]+)", "([^"]+)", "([^"]+)", (\d+), (\d+), (\d+)\}',table)]
assert source==embedded, 'Model source differs from CSV'
for p in root.rglob('*.json'):
    json.loads(p.read_text(encoding='utf-8'))
report=root/'DataInsight.Report'
definition=json.loads((report/'definition.pbir').read_text(encoding='utf-8'))
assert (report/definition['datasetReference']['byPath']['path']).is_dir()
for p in (report/'definition/pages').glob('*/visuals/*/visual.json'):
    visual=json.loads(p.read_text(encoding='utf-8'))
    assert p.parent.name==visual['name']
    for role in visual['visual']['query']['queryState'].values():
        for q in role['projections']:
            kind,field=next(iter(q['field'].items()))
            assert field['Expression']['SourceRef']['Entity']=='Sales'
            prop=field['Property']
            assert (f"measure '{prop}' =" if kind=='Measure' else f"column {prop}\n") in table, prop
rev=sum(r[3]*r[4] for r in source);profit=sum(r[3]*(r[4]-r[5]) for r in source)
print(f"Rows {len(source)}, revenue {rev}, gross profit {profit}, units {sum(r[3] for r in source)}, margin {profit/rev:.2%}")
