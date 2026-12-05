"""Library used by trk.py: parse control codes, classify text kind (D/N/P), show, wrap and assemble a translation
with the SOURCE's own control codes and automatic line wrap."""
import sys,json,re,collections
FREEC={"0001","001F","0016","0017","0093","0094"}
INLINE80={"0005","0016","0018","0019","001B","001C","001D","001E","001F","0020","0021","0022","0024","0025"}
TOK=re.compile(r"(@0080@[0-9A-F]{4}|@0010@[0-9A-F]{4}|@[0-9A-F]{4})")
PAGE={"0003","0004","0005","0006","0007"}
POS={"0008","0009","000A","000B","000C","000D","000E","000F"}
def parse(s):
    """-> list of ('c',code) structural / ('r',text) runs. @0001 right after a code is structural; otherwise it is a free line break"""
    items=[]; cur=""
    def flush():
        nonlocal cur
        if cur.strip(): items.append(("r",cur.strip()))
        cur=""
    for t in TOK.split(s):
        if not t: continue
        if TOK.fullmatch(t):
            c=t[1:]
            if t.startswith("@0080@") and t[6:] in INLINE80: cur+=t; continue
            if c in ("001F","0016","0017","0093","0094"): continue
            if c=="0001":
                if cur.strip(): cur+=" "          # free line break inside a run
                else: flush(); items.append(("c",t))
                continue
            flush(); items.append(("c",t)); continue
        cur+=t
    flush(); return items
def kind_of(items):
    codes=[v[1:5] for k,v in items if k=="c"]
    if any(c in POS or v.startswith("@0010@") for (k,v),c in zip([i for i in items if i[0]=="c"],codes)): return "D"
    if any(c in PAGE or c=="0002" for c in codes): return "N"
    return "P"
PTAIL=re.compile(r"(?:@001[89AB])+$")
def p_split(src):
    """short UI text -> (lines the translator sees, tail codes to re-append, tail_is_own_line).
    Yes/No prompt codes (@0018/@0019/@001A/@001B) at the end are structural, not translatable."""
    ls=[re.sub(r"@(001F|0016|0017)","",l).strip() for l in src.split("@0001")]
    tail=""; own=False
    if ls and PTAIL.fullmatch(ls[-1]) and len(ls)>1: tail=ls.pop(); own=True
    else:
        m=PTAIL.search(ls[-1]) if ls else None
        if m: tail=m.group(); ls[-1]=ls[-1][:m.start()].strip()
    return ls,tail,own
def show(src_rows, ids):
    for r in src_rows:
        if r["id"] not in ids: continue
        items=parse(r["src"]); k=kind_of(items)
        if k=="P":
            lines=p_split(r["src"])[0]
            print("#%04x P %s"%(r["id"]," ¶ ".join(lines))); continue
        out=[]; pend=[]; first=True
        for it in items:
            if it[0]=="c":
                if it[1] not in ("@0003","@0001"): pend.append(it[1][1:])
                continue
            mark=("⟨"+"".join(pend)+"⟩ ") if pend else ""
            out.append(("" if first else "¶ ")+mark+it[1]); first=False; pend=[]
        print("#%04x %s %s"%(r["id"],k," ".join(out)))
def cw(ch,inline=False):
    return 1.0 if ord(ch)>0x7F else 0.5
def width(txt):
    w=0; i=0
    while i<len(txt):
        m=re.match(r"@0080@0020|@0080@0024",txt[i:])
        if m: w+=4; i+=len(m.group()); continue
        m=re.match(r"@0080@[0-9A-F]{4}|@[0-9A-F]{4}",txt[i:])
        if m: i+=len(m.group()); continue
        w+=cw(txt[i]); i+=1
    return w
NOHEAD=set("，。、！？；：）」』”’》〉】〕…—～·%")
NOTAIL=set("（「『“‘《〈【〔")
WRAP_TOKEN = re.compile(r"@0080@[0-9A-F]{4}|@[0-9A-F]{4}|……|——|.", re.S)

def wrap(txt,maxw):
    chunks = []
    controls = ""
    previous = ""
    for token in WRAP_TOKEN.findall(txt):
        if token.startswith("@") and len(token) > 1:
            controls += token
            continue
        if chunks and (token[0] in NOHEAD or previous in NOTAIL):
            chunks[-1] += controls + token
        else:
            chunks.append(controls + token)
        previous = token[-1]
        controls = ""
    if controls:
        if chunks:
            chunks[-1] += controls
        else:
            chunks.append(controls)

    lines = []
    line = ""
    line_width = 0
    for chunk in chunks:
        chunk_width = width(chunk)
        if line and line_width + chunk_width > maxw:
            lines.append(line)
            line = ""
            line_width = 0
        if line or chunk != " ":
            line += chunk
            line_width += chunk_width
    if line:
        lines.append(line)
    return lines
def assemble(src,runs,limits=None):
    items=parse(src); k=kind_of(items)
    if k=="P":
        lines,tail,own=p_split(src)
        if len(runs)!=len(lines): return None,"P: need %d runs, got %d"%(len(lines),len(runs))
        return "@0001".join(runs)+(("@0001" if own else "")+tail),None
    nrun=sum(1 for i in items if i[0]=="r")
    if len(runs)!=nrun: return None,"need %d runs, got %d"%(nrun,len(runs))
    W=14 if k=="D" else 16
    maxl=2
    out=[]; ri=iter(runs); prev_code=None
    for it in items:
        if it[0]=="c": out.append(it[1]); prev_code=it[1]; continue
        txt=next(ri)
        lines=wrap(txt,W)
        ml=maxl if k=="D" else 3
        pages=[lines[i:i+ml] for i in range(0,len(lines),ml)] or [[]]
        body=""
        for pi,pg in enumerate(pages):
            if pi>0: body+="@0003@0001"
            body+="@0001".join(pg)
        out.append(body)
    return "".join(out),None
