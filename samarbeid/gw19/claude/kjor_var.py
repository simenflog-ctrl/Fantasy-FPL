"""Følsomhet. Bruk: python kjor_var.py <navn>  (skriver claude/minutter_<navn>.csv og claude/<navn>/)"""
import sys, json; sys.path.insert(0, 'samarbeid/motor'); import kjor
H = 'id,lag,gw_fra,gw_til,faktor,p_start,forventede_min,kilde\n'
HA = '411,,19,19,0.95,,,Haaland\n'; BA = '249,,19,19,0.8,,,Barry\n'; JP = '165,,19,19,,0.70,58,João Pedro\n'
V = {'utvidet': HA + BA + JP, 'uten_overstyring': '', 'barry_starter': HA + JP, 'barry_benk': HA + JP + '249,,19,19,0.5,,,Barry: benk\n',
     'thiago_90': HA + BA + JP + '106,,19,19,,0.93,82,Thiago: 440 av 450 min i fem siste\n'}
n = sys.argv[1]; open(f'samarbeid/gw19/claude/minutter_{n}.csv', 'w').write(H + V[n])
o = json.load(open('samarbeid/gw19/motor/oppsett.json')); o['ft_folsomhet'] = []; o['overstyringer'] = f'claude/minutter_{n}.csv'
o['alternativer'] += [{"navn": "Isak", "ut": [249], "inn": [379]}, {"navn": "Thiago_Szob", "ut": [249, 453], "inn": [106, 368]},
                      {"navn": "Rudoni_Szob", "ut": [183], "inn": [368]}, {"navn": "NJackson_Rudoni_Szob", "ut": [249, 183], "inn": [166, 368]}]
kjor.kjor('samarbeid/gw19', ut='samarbeid/gw19/claude/' + n, oppsett=o)
