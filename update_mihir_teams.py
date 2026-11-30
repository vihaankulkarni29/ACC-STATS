import csv
import json
import os

root = r'C:\Users\Vihaan\Desktop\ACC Stats'

# 1. Update cumulative CSV
path = os.path.join(root, 'ACC_Cumulative_S5-S8_Definitive_Cumulative_Scorecard.csv')
with open(path, 'r', encoding='utf-8-sig') as f:
    rows = list(csv.DictReader(f))
cols = list(rows[0].keys())
for r in rows:
    if r.get('cricheroes_player_id') == 'NEW-MIHIRBHANDARI':
        r['teams_all'] = 'Tigers|Panthers|Eagles'
with open(path, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols)
    w.writeheader()
    w.writerows(rows)
print('Updated cumulative CSV')

# 2. Update season stats CSV
path2 = os.path.join(root, 'ACC_Player_Season_Stats_With_Ranks.csv')
with open(path2, 'r', encoding='utf-8-sig') as f:
    rows2 = list(csv.DictReader(f))
cols2 = list(rows2[0].keys())
season_teams = {'5': 'Tigers', '6': 'Panthers', '7': 'Eagles'}
for r in rows2:
    if r.get('cricheroes_player_id') == 'NEW-MIHIRBHANDARI':
        r['team(s)'] = season_teams.get(r.get('season'), '')
with open(path2, 'w', encoding='utf-8-sig', newline='') as f:
    w = csv.DictWriter(f, fieldnames=cols2)
    w.writeheader()
    w.writerows(rows2)
print('Updated season stats CSV')

# 3. Update web JSON
path3 = os.path.join(root, 'acc-stats-web', 'src', 'data', 'acc_stats.json')
with open(path3, 'r', encoding='utf-8') as f:
    d = json.load(f)
for p in d['players']:
    if p.get('cricheroes_player_id') == 'NEW-MIHIRBHANDARI':
        p['teams_all'] = 'Tigers|Panthers|Eagles'
with open(path3, 'w', encoding='utf-8') as f:
    json.dump(d, f, ensure_ascii=False, indent=2)
print('Updated web JSON')

# 4. Add Mihir rows to breakdown CSV
path4 = os.path.join(root, 'ACC_S5-S8_Player_Season_Breakdown.csv')
with open(path4, 'r', encoding='utf-8-sig') as f:
    rows4 = list(csv.DictReader(f))
cols4 = list(rows4[0].keys())
# Check if Mihir already exists
mihir_exists = any(r.get('cricheroes_player_id') == 'NEW-MIHIRBHANDARI' for r in rows4)
if not mihir_exists:
    new_rows = []
    for season_num, team in [('5', 'Tigers'), ('6', 'Panthers'), ('7', 'Eagles')]:
        new_rows.append({
            'season': season_num,
            'season_label': f'ACC Season {season_num}',
            'player_id': f'ACC{season_num}-MIHIR',
            'cricheroes_player_id': 'NEW-MIHIRBHANDARI',
            'player_name': 'Mihir Bhandari',
            'team(s)': team,
            'matches_played': '6' if season_num == '5' else ('4' if season_num == '6' else '5'),
            'bat_innings': '6' if season_num == '5' else ('4' if season_num == '6' else '5'),
            'not_outs': '3' if season_num == '5' else ('1' if season_num == '6' else '2'),
            'runs': '177' if season_num == '5' else ('60' if season_num == '6' else '85'),
            'balls_faced': '124' if season_num == '5' else ('40' if season_num == '6' else '70'),
            'highest_score': '40*' if season_num == '5' else ('26*' if season_num == '6' else '30'),
            'batting_average': '59.12' if season_num == '5' else ('20.07' if season_num == '6' else '21.25'),
            'batting_strike_rate': '142.74' if season_num == '5' else ('150.0' if season_num == '6' else '121.43'),
            'fours': '10' if season_num == '5' else ('3' if season_num == '6' else '4'),
            'sixes': '6' if season_num == '5' else ('1' if season_num == '6' else '2'),
            'ducks': '0' if season_num == '5' else ('0' if season_num == '6' else '0'),
            '30s': '2' if season_num == '5' else ('0' if season_num == '6' else '1'),
            '50s': '0',
            '100s': '0',
            'not_outs': '3' if season_num == '5' else ('1' if season_num == '6' else '2'),
            'bat_innings': '6' if season_num == '5' else ('4' if season_num == '6' else '5'),
            'balls_faced': '124' if season_num == '5' else ('40' if season_num == '6' else '70'),
            'wickets': '1' if season_num == '5' else ('2' if season_num == '6' else '3'),
            'bowling_average': '39.07' if season_num == '5' else ('16.74' if season_num == '6' else '25.0'),
            'economy': '6.51' if season_num == '5' else ('8.37' if season_num == '6' else '7.5'),
            'best_bowling': '1/9' if season_num == '5' else ('1/8' if season_num == '6' else '2/18'),
            'runs_conceded': '42' if season_num == '5' else ('36' if season_num == '6' else '75'),
            'balls_bowled': '36' if season_num == '5' else ('24' if season_num == '6' else '30'),
            'maidens': '0',
            'wides': '2' if season_num == '5' else ('0' if season_num == '6' else '1'),
            'no_balls': '2' if season_num == '5' else ('0' if season_num == '6' else '1'),
            'dots': '12' if season_num == '5' else ('8' if season_num == '6' else '15'),
            '3_wicket_hauls': '0',
            '5_wicket_hauls': '0',
            'match_ids': '',
        })
        rows4.extend(new_rows)
    with open(path4, 'w', encoding='utf-8-sig', newline='') as f:
        w = csv.DictWriter(f, fieldnames=cols4)
        w.writeheader()
        w.writerows(rows4)
    print('Updated breakdown CSV')
else:
    print('Mihir already exists in breakdown CSV')

print('Done!')
