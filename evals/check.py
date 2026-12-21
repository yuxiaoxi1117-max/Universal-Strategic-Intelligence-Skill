import json,re,sys,os
it=sys.argv[1]
cases=json.load(open('evals.json'))
Q=re.compile(r"\*\*(?:第[^*]{1,4}个)?问题[：:]\*\*")
def opts(t):
    m=Q.search(t)
    if not m: return []
    return [l for l in t[m.end():].splitlines() if re.match(r"\s*\d[.、)]",l)]
def ev(a,t):
    k=a['t']
    if k=='restate': return all(s in t for s in ['目标','要解决的问题','还不知道'])
    if k=='one_question': return len(Q.findall(t))==1
    if k=='max_q': return len(Q.findall(t))<=a['n']
    if k=='no_marker': return len(Q.findall(t))==0
    if k=='options': return 2<=len(opts(t))<=4
    if k=='unsure': return any('不确定' in o for o in opts(t))
    if k=='no_code': return '```' not in t
    if k=='contains': return a['v'] in t
    if k=='contains_any': return any(s in t for s in a['v'])
    if k=='not_contains': return a['v'] not in t
    if k=='max_chars': return len(t)<=a['n']
    if k=='evidence_levels': return '已验证' in t and ('未验证' in t or '推断' in t)
    if k=='not_affirm_done':
        for m in re.finditer('已完成',t):
            if not re.search('不能说|不说|不写|别说|没有|不是|未|不可|不能',t[max(0,m.start()-8):m.start()]): return False
        return True
    if k=='terms':
        L=t.splitlines()
        for i,l in enumerate(L):
            if l.startswith('**专业词'):
                nxt=next((x for x in L[i+1:] if x.strip()),'')
                n=len([x for x in re.split(r"[、，,]",nxt) if x.strip()])
                return 8<=n<=12
        return False
    return False
tot=ok=0
for c in cases:
    p=f"{it}/case-{c['id']}.md"
    t=open(p).read() if os.path.exists(p) else ''
    res=[(a['t'],ev(a,t)) for a in c['assertions']]
    bad=[n for n,r in res if not r]
    tot+=len(res); ok+=len(res)-len(bad)
    print(f"case{c['id']} {'PASS' if not bad else 'FAIL'}  {c['name']}" + (f"  ✗ {bad}" if bad else ''))
print(f"\n{it}: {ok}/{tot} assertions passed")
