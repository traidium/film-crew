#!/usr/bin/env python3
"""Lightweight lint for video-generation prompts.
Usage: python lint_prompt.py prompt.txt [--duration SECONDS]
Heuristic checks only; it reports warnings, it does not rewrite."""
import re, sys

def parse_time(x):
    x=x.strip()
    if ':' in x:
        m,s=x.split(':'); return int(m)*60+float(s)
    return float(x)

def main():
    if len(sys.argv)<2:
        print(__doc__); sys.exit(1)
    text=open(sys.argv[1],encoding='utf-8').read()
    dur=None
    if '--duration' in sys.argv:
        dur=float(sys.argv[sys.argv.index('--duration')+1])
    warns=[]
    low=text.lower()

    # 1. time ranges
    rng=re.findall(r'(\d{1,2}(?::\d{2}(?:\.\d+)?|(?:\.\d+)?))\s*(?:s|sec|seconds)?\s*[–\-—to]+\s*(\d{1,2}(?::\d{2}(?:\.\d+)?|(?:\.\d+)?))\s*(?:s|sec|seconds)\b',text)
    spans=[]
    for a,b in rng:
        try:
            a2,b2=parse_time(a),parse_time(b)
            if b2>a2: spans.append((a2,b2))
        except: pass
    spans=sorted(set(spans))
    if spans:
        # check chain overlap/gaps among top-level shot spans (ignore nested inside bigger spans)
        top=[]
        for sp in spans:
            if not any(o[0]<=sp[0] and sp[1]<=o[1] and o!=sp for o in spans if (o[1]-o[0])>(sp[1]-sp[0])+0.001):
                top.append(sp)
        for i in range(1,len(top)):
            if top[i][0]<top[i-1][1]-0.01 and top[i][0]!=top[i-1][0]:
                warns.append(f"time ranges overlap: {top[i-1]} and {top[i]}")
            elif top[i][0]>top[i-1][1]+0.01:
                warns.append(f"gap between {top[i-1][1]} and {top[i][0]} s")
        end=max(b for _,b in spans)
        if dur and abs(end-dur)>0.6:
            warns.append(f"last time {end} s differs from stated duration {dur} s")
    # 2. music ban
    if not re.search(r'no (background )?music|no score|music off|无音乐|no bgm',low):
        warns.append("no explicit music ban found")
    # 3. text ban
    if not re.search(r'no (on-screen )?text|no subtitles|no captions|无字幕',low):
        warns.append("no explicit subtitles/text ban found")
    # 4. references with roles
    refs=set(re.findall(r'<<<([^>]+)>>>|@(?:image|video|audio)[ _]?\d+',text))
    ids=re.findall(r'<<<([^>]+)>>>',text)
    for rid in sorted(set(ids)):
        m=re.search(re.escape('<<<'+rid+'>>>')+r'\s*(?:=|—|-|:)\s*(\S+)',text)
        if not m:
            warns.append(f"reference {rid} is never given a role line (use '<<<id>>> = role')")
    # 5. cut count vs stated
    m=re.search(r'(\d+|one|two|three|four|five)\s+(?:hard\s+)?cuts?\b',low)
    words={'one':1,'two':2,'three':3,'four':4,'five':5}
    if m:
        n=words.get(m.group(1)) or int(m.group(1))
        cuts=len(re.findall(r'hard cut at|cut:\s*hard|^\s*hard cut|cuts? at',low,flags=re.M))
        warns.append(f"info: prompt states {n} cut(s); verify each is listed once in FORMAT and once in the shot (found {cuts} cut mentions)")
    # 6. dialogue-aloud lock for silent clips
    if re.search(r'no dialogue|nobody speaks|silent',low) and 'never spoken' not in low and 'not spoken' not in low:
        warns.append("silent clip: consider 'nothing is spoken; everything written is direction' + 'Count of spoken words: zero'")
    # 7. counts
    if not re.search(r'exactly (one|two|three|four|five|six|seven|eight|nine|\d+)',low):
        warns.append("no 'exactly N' count lock found for people/props")
    # 8. left/right frame of reference
    if re.search(r'\b(left|right)\b',low) and not re.search(r'from the camera|frame[- ]?left|frame[- ]?right|screen[- ]?left|screen[- ]?right|viewer',low):
        warns.append("left/right used without declaring frame of reference (say 'from the camera')")
    # 9. sketches never cuts
    if re.search(r'sketch',low) and 'never' not in low:
        warns.append("sketches mentioned without 'moments not shots / never copy' wording")
    # 10. a hard rule repeated
    if len(text)>1500 and low.count('critical')+low.count('failed take')+low.count('very important')<1:
        warns.append("long prompt without any named CRITICAL / failed-take / VERY IMPORTANT block")
    if warns:
        print("LINT REPORT")
        for w in warns: print(" -",w)
    else:
        print("OK: no structural warnings")

if __name__=='__main__':
    main()
