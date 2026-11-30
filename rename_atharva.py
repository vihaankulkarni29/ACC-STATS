import csv
import json
import os

root = r'C:\Users\Vihaan\Desktop\ACC Stats'

# 1. Update cumulative CSV
path = os.path.join(root, 'ACC_Cumulative_S5-S8_Definitive_Cumulative_Scorecard.csv')
with open(path, 'r', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
cols = list(rows[0].keys())
updated = 0
for r in rows:
    if r.get('player_name') == 'Atharva EXTC':
        r['player_name'] = 'Atharva Gandhi'
        variants = [v.strip() for v in str(r.get('name_variants', '')).split('|') if v.strip()]
        if 'Atharva EXTC' not in variants:
            variants.append('Atharva EXTC')
        r['name_variants'] = '|'.join(variants)
        updated += 1
with open(path, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
print(f'Updated cumulative CSV: {updated} rows')

# 2. Update season stats CSV
path2 = os.path.join(root, 'ACC_Player_Season_Stats_With_Ranks.csv')
with open(path2, 'r', encoding='utf-8-sig') as f:
    rows2 = list(csv.DictReader(f))
cols2 = list(rows2[0].keys())
updated2 = 0
for r in rows2:
    if r.get('player_name') == 'Atharva EXTC':
        r['player_name'] = 'Atharva Gandhi'
        updated2 += 1
with open(path2, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols2)
    w.writeheader()
    w.writerows(rows2)
print(f'Updated season stats CSV: {updated2} rows')

# 3. Update breakdown CSV
path3 = os.path.join(root, 'ACC_S5-S8_Player_Season_Breakdown.csv')
with open(path3, 'r', encoding='utf-8-sig') as f:
    rows3 = list(csv.DictReader(f))
cols3 = list(rows3[0].keys())
updated3 = 0
for r in rows3:
    if r.get('player_name') == 'Atharva EXTC':
        r['player_name'] = 'Atharva Gandhi'
        updated3 += 1
with open(path3, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols3)
    w.writeheader()
    w.writerows(rows3)
print(f'Updated breakdown CSV: {updated3} rows')

# 4. Update web JSON
path4 = os.path.join(root, 'acc-stats-web', 'src', 'data', 'acc_stats.json')
with open(path4, 'r', encoding='utf-8') as f:
    d = json.load(f)
updated4 = 0
for p in d['players']:
    if p.get('player_name') == 'Atharva EXTC':
        p['player_name'] = 'Atharva Gandhi'
        variants = [v.strip() for v in str(p.get('name_variants', '')).split('|') if v.strip()]
        if 'Atharva EXTC' not in variants:
            variants.append('Atharva EXTC')
        p['name_variants'] = '|'.join(variants)
        updated4 += 1
with open(path4, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
print(f'Updated web JSON: {updated4} players')

print('Done! Atharva EXTC renamed to Atharva Gandhi across all files')
