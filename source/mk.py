# compact source -> template markdown. Input format: blocks separated by lines "@@ N"
# inside a block, lines: "M: ..." simple meaning; "W: ..." waqi; "K: word = meaning" (repeatable);
# "T: ..." mufassir; "X: Label | text" extra section (repeatable, in order); "S: ..." asbab (default none);
# "R: refs"; "F: ..." faida; "SH: doubt | reply"
import sys,re
src=open(sys.argv[1]).read()
head,*blocks=re.split(r'^@@ ',src,flags=re.M)
tail=''
if '@@END' in blocks[-1]:
    blocks[-1],tail=blocks[-1].split('@@END',1)
out=[head.rstrip()+'\n']
order=['اللغة والبلاغة','القراءات','الإعجاز','أقوال العلماء المتأخرين','الحديث','الأحكام']
for b in blocks:
    lines=b.strip().split('\n'); n=lines[0].strip()
    d={'K':[],'X':[]}
    for l in lines[1:]:
        if not l.strip(): continue
        k,v=l.split(': ',1)
        if k in('K','X'): d[k].append(v)
        else: d[k]=v
    s=f"## الآية {n}\n\n### المعنى ببساطة\n\n{d['M']}\n\n### للتعمّق\n\n**في واقعنا اليوم.** {d['W']}\n\n**معاني الكلمات.**\n\n"
    for kv in d['K']:
        w,m=kv.split(' = ',1); s+=f"- **{w}**: {m}\n"
    s+=f"\n**أقوال المفسرين.** {d['T']}\n\n"
    ex={}
    for x in d['X']:
        lab,t=x.split(' | ',1); ex[lab]=t
    for lab in ['اللغة والبلاغة','القراءات']:
        if lab in ex: s+=f"**{lab}.** {ex.pop(lab)}\n\n"
    s+=f"**أسباب النزول.** {d.get('S','لا سبب نزول خاص.')}\n\n"
    for lab in ['الإعجاز']:
        if lab in ex: s+=f"**{lab}.** {ex.pop(lab)}\n\n"
    if 'R' in d: s+=f"**الربط بآيات أخرى.** {d['R']}\n\n"
    for lab in ['أقوال العلماء المتأخرين','الحديث','الأحكام']:
        if lab in ex: s+=f"**{lab}.** {ex.pop(lab)}\n\n"
    assert not ex, (n,ex)
    if 'SH' in d:
        q,r=d['SH'].split(' | ',1)
        s+=f"**شبهة معاصرة والرد عليها.**\n\n- **الشبهة:** {q}\n- **الرد:** {r}\n\n"
    s+=f"**فائدة عملية (من تبسيطي).** {d['F']}\n"
    out.append(s)
open(sys.argv[2],'w').write('\n'.join(out)+'\n'+tail.strip()+'\n')
