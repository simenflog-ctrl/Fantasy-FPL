"""Følsomhet uten skadetest. Bruk: python kjor_var.py <ut> <overstyringsfil>"""
import sys,json;sys.path.insert(0,'samarbeid/motor');import kjor
o=json.load(open('samarbeid/gw18/motor/oppsett.json'));o['skadesim']['trekk']=0;o['overstyringer']='claude/'+sys.argv[2]
kjor.kjor('samarbeid/gw18',ut='samarbeid/gw18/claude/'+sys.argv[1],oppsett=o)
