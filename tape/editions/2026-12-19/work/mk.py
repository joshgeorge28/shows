import json
ns={}; [exec(open(p,encoding='utf-8').read(),ns) for p in ('part1.py','part2.py','part3.py')]
json.dump(ns['PLAN'],open('../plan.json','w',encoding='utf-8'),ensure_ascii=False,indent=1)
