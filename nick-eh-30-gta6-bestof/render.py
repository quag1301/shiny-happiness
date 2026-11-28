import os, re, json, subprocess, urllib.request, concurrent.futures as cf, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from resolve import resolve
from ph import C

R = os.path.dirname(os.path.abspath(__file__))
N = R + '/nick'
OUT = N + '/render'; os.makedirs(OUT, exist_ok=True)
SRC = N + '/src'; os.makedirs(SRC, exist_ok=True)
FONT_T = R + '/fonts/Anton-Regular.ttf'
FONT_C = R + '/fonts/LuckiestGuy-Regular.ttf'
W, H, FPS = 1920, 1080, 30
METER = {0: None, 1: 100, 2: 82, 3: 70, 4: 52, 5: 41, 6: 26, 7: 13, 8: 6, 9: 2, 10: 0}
PROF = re.compile(r"(motherfuck\w*|fuck\w*|shit\w*|bitch\w*|dick\w*|asshole\w*|cunt\w*|pussy)", re.I)
FACE = (0, 180, 445, 520)  # x,y,w,h of facecam in 1080p

def sh(cmd, **k):
    r = subprocess.run(cmd, capture_output=True, text=True, **k)
    if r.returncode: print(' '.join(map(str, cmd))[:600]); print(r.stderr[-3000:]); raise SystemExit(1)
    return r.stdout

# ---------------- source download (1080p60 fMP4 segments) ----------------
import threading
_pl = {}; _lk = threading.Lock()
def playlist(vod, q='1080p60'):
    with _lk: return _playlist(vod, q)
def _playlist(vod, q):
    if (vod, q) in _pl: return _pl[(vod, q)]
    pls = [l.strip() for l in open(f'{N}/pl_{vod}.txt') if l.strip()]
    url = [p for p in pls if f'/{q}/' in p][0]
    cache = f'{N}/m3u8cache_{vod}_{q}.m3u8'
    if not os.path.exists(cache):
        open(cache + '.t', 'wb').write(urllib.request.urlopen(url).read()); os.replace(cache + '.t', cache)
    base = url.rsplit('/', 1)[0]; segs = []; t = 0; d = None; init = None
    for l in open(cache).read().splitlines():
        if l.startswith('#EXT-X-MAP:'): init = l.split('URI="')[1].split('"')[0]
        elif l.startswith('#EXTINF:'): d = float(l[8:].split(',')[0])
        elif l and not l.startswith('#'): segs.append((t, d, l, init)); t += d
    _pl[(vod, q)] = (base, segs); return _pl[(vod, q)]

def fetch(u):
    for a in range(5):
        try: return urllib.request.urlopen(u, timeout=60).read()
        except Exception as e: err = e
    raise err

def get_source(vod, A, B):
    """returns (path, offset_of_A_in_file)"""
    base, segs = playlist(vod)
    sel = [s for s in segs if s[0] + s[1] > A - 0.5 and s[0] < B + 0.5]
    path = f'{SRC}/{vod}_{int(sel[0][0])}_{int(sel[-1][0])}.mp4'
    if not os.path.exists(path):
        with cf.ThreadPoolExecutor(8) as ex: datas = list(ex.map(lambda s: fetch(base + '/' + s[2]), sel))
        tmp = path + '.frag.mp4'; last = None
        with open(tmp, 'wb') as f:
            for s, b in zip(sel, datas):
                if s[3] != last: f.write(fetch(base + '/' + s[3])); last = s[3]
                f.write(b)
        sh(['ffmpeg', '-y', '-loglevel', 'error', '-i', tmp, '-c', 'copy', '-avoid_negative_ts', 'make_zero', path]); os.remove(tmp)
    st = float(sh(['ffprobe', '-v', 'error', '-show_entries', 'format=start_time', '-of', 'csv=p=0', path]).strip() or 0)
    return path, A - sel[0][0] + st

# ---------------- graphics ----------------
def font(p, s): return ImageFont.truetype(p, s)
def meter_color(v):
    # green -> yellow -> red
    if v >= 50: t = (100 - v) / 50; return (int(60 + 195 * t), 220, 70)
    t = v / 50; return (240, int(40 + 180 * t), 50)

def draw_meter(d, x, y, w, h, v, label=True, big=False):
    d.rounded_rectangle([x - 6, y - 6, x + w + 6, y + h + 6], radius=h // 2 + 6, fill=(0, 0, 0, 200))
    d.rounded_rectangle([x, y, x + w, y + h], radius=h // 2, fill=(60, 60, 60, 255))
    fw = max(int(w * v / 100), h if v > 0 else 0)
    if fw: d.rounded_rectangle([x, y, x + fw, y + h], radius=h // 2, fill=meter_color(v) + (255,))
    f = font(FONT_T, int(h * 0.8))
    txt = f'{int(round(v))}%'
    d.text((x + w / 2, y + h / 2), txt, font=f, anchor='mm', fill='white', stroke_width=3, stroke_fill='black')
    if label:
        lf = font(FONT_T, int(h * (0.9 if big else 0.75)))
        d.text((x + w / 2, y - 12), 'FAMILY FRIENDLY METER', font=lf, anchor='md', fill='white', stroke_width=4, stroke_fill='black')

def meter_png(v):
    p = f'{OUT}/meter_{v}.png'
    if not os.path.exists(p):
        im = Image.new('RGBA', (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        draw_meter(d, W - 470, 70, 420, 38, v)
        im.save(p)
    return p

def bg_card(seed_img=None):
    if seed_img and os.path.exists(seed_img):
        im = Image.open(seed_img).convert('RGB').resize((W, H)).filter(ImageFilter.GaussianBlur(18))
        im = Image.blend(im, Image.new('RGB', (W, H), (10, 0, 0)), 0.6)
    else:
        im = Image.new('RGB', (W, H), (12, 12, 14))
    d = ImageDraw.Draw(im, 'RGBA')
    for i in range(-H, W, 120): d.polygon([(i, 0), (i + 60, 0), (i + 60 + H, H), (i + H, H)], fill=(255, 30, 30, 18))
    return im

def write_frames_video(frames_fn, n, path, audio_filter):
    p = subprocess.Popen(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', str(FPS), '-i', '-',
                          '-f', 'lavfi', '-i', audio_filter, '-shortest', '-c:v', 'libx264', '-preset', 'faster', '-crf', '18', '-pix_fmt', 'yuv420p',
                          '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', path], stdin=subprocess.PIPE)
    for i in range(n): p.stdin.write(frames_fn(i).tobytes())
    p.stdin.close(); assert p.wait() == 0

BOOM = "aevalsrc='0.9*sin(2*PI*(55-25*t)*t)*exp(-3.5*t)+0.25*(random(0)*2-1)*exp(-14*t)|0.9*sin(2*PI*(55-25*t)*t)*exp(-3.5*t)+0.25*(random(1)*2-1)*exp(-14*t)':s=48000:d={d}"

def ease(t): return 1 - (1 - t) ** 3

def day_card(day, sub, path, seed):
    prev = METER[day - 1] if day > 1 else 100; cur = METER[day]
    n = int(1.9 * FPS); base = bg_card(seed)
    ft = font(FONT_T, 300); fs = font(FONT_C, 78)
    def fr(i):
        t = i / (n - 1); im = base.copy(); d = ImageDraw.Draw(im, 'RGBA')
        sc = 1.0 + 0.25 * max(0, 1 - i / 5)  # slam in
        f2 = font(FONT_T, int(300 * sc))
        sx = (8 * math.sin(i * 2.3) if i < 8 else 0)
        d.text((W / 2 + sx, 400), f'DAY {day}', font=f2, anchor='mm', fill='white', stroke_width=10, stroke_fill='black')
        if i >= 4: d.text((W / 2, 610), sub, font=fs, anchor='mm', fill=(255, 214, 0), stroke_width=6, stroke_fill='black')
        v = prev + (cur - prev) * ease(min(1, max(0, (t - 0.2) / 0.55)))
        draw_meter(d, W / 2 - 500, 800, 1000, 70, v, big=True)
        return im
    write_frames_video(fr, n, path, BOOM.format(d=n / FPS))

def title_card(path, seed):
    n = int(3.2 * FPS); base = bg_card(seed)
    lines = [('GTA 6 TURNED', 150, 'white'), ('NICK EH 30', 230, (255, 214, 0)), ('INTO A MONSTER', 190, (255, 50, 50))]
    def fr(i):
        im = base.copy(); d = ImageDraw.Draw(im, 'RGBA'); y = 250
        for k, (txt, s, col) in enumerate(lines):
            ap = i - k * 7
            if ap >= 0:
                sc = 1 + 0.4 * max(0, 1 - ap / 5); f = font(FONT_T, int(s * sc))
                jx = 10 * math.sin(ap * 3) if ap < 6 else 0
                d.text((W / 2 + jx, y + s / 2), txt, font=f, anchor='mm', fill=col, stroke_width=12, stroke_fill='black')
            y += s + 30
        return im
    write_frames_video(fr, n, path, "aevalsrc='0.9*sin(2*PI*(55-25*mod(t,0.2333))*mod(t,0.2333))*exp(-6*mod(t,0.2333))*lt(t,0.7)+0.8*sin(2*PI*(45-15*(t-0.7))*(t-0.7))*exp(-1.5*(t-0.7))*gte(t,0.7)':s=48000:d=3.2,pan=stereo|c0=c0|c1=c0")

def end_card(path, seed):
    n = int(4.5 * FPS); base = bg_card(seed)
    def fr(i):
        t = i / (n - 1); im = base.copy(); d = ImageDraw.Draw(im, 'RGBA')
        d.text((W / 2, 260), '10 DAYS. 1 CONTROLLER.', font=font(FONT_T, 110), anchor='mm', fill='white', stroke_width=8, stroke_fill='black')
        d.text((W / 2, 400), 'ZERO FAMILY FRIENDLY', font=font(FONT_T, 150), anchor='mm', fill=(255, 50, 50), stroke_width=10, stroke_fill='black')
        draw_meter(d, W / 2 - 500, 600, 1000, 70, 0, big=True)
        if i > 30:
            d.text((W / 2, 860), '"never back down, never give up" - Nick Eh 30 (probably about NPCs)', font=font(FONT_C, 52), anchor='mm', fill=(255, 214, 0), stroke_width=5, stroke_fill='black')
        return im
    write_frames_video(fr, n, path, BOOM.format(d=4.5))

# ---------------- captions (ASS) ----------------
def ass_time(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f'{h}:{m:02d}:{s:05.2f}'

def clean(txt):
    def r(m):
        w = m.group(0); return w[0] + '*' * (len(w) - 2) + w[-1] if len(w) > 2 else w
    return PROF.sub(r, txt)

ASS_HEAD = f"""[Script Info]
ScriptType: v4.00+
PlayResX: {W}
PlayResY: {H}
WrapStyle: 0

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,Luckiest Guy,74,&H00FFFFFF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,6,3,2,140,140,120,1
Style: Tag,Anton,62,&H0000D6FF,&H00FFFFFF,&H00000000,&H96000000,0,0,0,0,100,100,1,0,1,5,2,8,100,100,60,1
Style: Cen,Anton,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&HA0000000,0,0,0,0,100,100,2,0,3,0,0,5,0,0,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
"""

def chunks(words, maxw=4, maxc=26):
    out = []; cur = []
    for w in words:
        cur.append(w)
        txt = ' '.join(x[0] for x in cur)
        if len(cur) >= maxw or len(txt) >= maxc or w[0][-1:] in '.?!,':
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out

def seg_ass(s, dur, path):
    ev = []
    cid = s['cid']; ws = C[cid]['ws']
    Wd = json.load(open(f'{N}/audio/c{cid:03d}.json'))['words']
    for disp, (_, pa, pb) in s['capr']:
        # word list from transcript in phrase range; use display words mapped by count
        tw = [w for w in Wd if pa - 0.01 <= ws + w['start'] / 1000 <= pb + 0.01]
        dw = disp.split()
        if not tw: continue
        # map display words onto transcript timings proportionally
        items = []
        for k, d in enumerate(dw):
            j = min(len(tw) - 1, int(k * len(tw) / len(dw)))
            items.append((d, ws + tw[j]['start'] / 1000 - s['A'], ws + tw[min(len(tw) - 1, j)]['end'] / 1000 - s['A']))
        cs = chunks(items)
        for n_, c in enumerate(cs):
            st = c[0][1]; en = cs[n_ + 1][0][1] if n_ + 1 < len(cs) else c[-1][2] + 0.5
            en = max(en, st + 0.45)
            txt = clean(' '.join(x[0] for x in c)).upper()
            ev.append((st, min(en, dur), 'Cap', r'{\fscx85\fscy85\t(0,90,\fscx100\fscy100)}' + txt))
    ev.sort(key=lambda e: e[0])
    for k in range(len(ev) - 1):
        if ev[k][1] > ev[k + 1][0]: ev[k] = (ev[k][0], ev[k + 1][0], ev[k][2], ev[k][3])
    if s.get('tag'):
        ev.append((0, min(dur, 3.2), 'Tag', s['tag'].upper()))
    if s.get('censor'):
        ev.append((0, dur, 'Cen', r'{\pos(1180,470)\c&H0000D6FF&\fs110}FAMILY FRIENDLY FILTER{\c&H00FFFFFF&\fs80}\N✅ ON ✅'))
    with open(path, 'w') as f:
        f.write(ASS_HEAD)
        for st, en, sty, txt in ev:
            if en <= st: continue
            f.write(f'Dialogue: 0,{ass_time(st)},{ass_time(en)},{sty},,0,0,0,,{txt}\n')

def bleeps(s):
    cid = s['cid']; ws = C[cid]['ws']; out = []
    for w in json.load(open(f'{N}/audio/c{cid:03d}.json'))['words']:
        a = ws + w['start'] / 1000; b = ws + w['end'] / 1000
        if PROF.search(w['text']) and b > s['A'] and a < s['B']:
            out.append((max(0, a - s['A'] - 0.03), min(s['B'] - s['A'], b - s['A'] + 0.03)))
    return out

# ---------------- segment render ----------------
def render_seg(i, s):
    out = f'{OUT}/seg_{i:03d}.mp4'
    if os.path.exists(out): return out
    src, off = get_source(s['vod'], s['A'], s['B'])
    dur = s['B'] - s['A']
    ass = f'{OUT}/seg_{i:03d}.ass'; seg_ass(s, dur, ass)
    v = METER[s.get('day', 0)]
    fx, fy, fw, fh = FACE
    vf = f"[0:v]fps={FPS},scale={W}:{H},setsar=1"
    if s.get('censor'):
        vf += f",split[a][b];[a]boxblur=40:3[bl];[b]crop={fw}:{fh}:{fx}:{fy}[fc];[bl][fc]overlay={fx}:{fy}"
    vf += "[v0];"
    if v is not None:
        vf += f"[v0][1:v]overlay=0:0[v1];"
    else:
        vf += "[v0]null[v1];"
    vf += f"[v1]subtitles={ass}:fontsdir={R}/fonts,fade=t=in:st=0:d=0.08,fade=t=out:st={dur - 0.08:.3f}:d=0.08[v]"
    bl = bleeps(s)
    if bl:
        en = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in bl)
        af = (f"[0:a]aresample=48000,aformat=channel_layouts=stereo,volume=0:enable='{en}'[a0];"
              f"sine=f=1000:sample_rate=48000:d={dur:.3f},volume=0.18,volume=0:enable='not({en})',aformat=channel_layouts=stereo[bp];"
              f"[a0][bp]amix=inputs=2:normalize=0,afade=t=in:d=0.05,afade=t=out:st={dur - 0.06:.3f}:d=0.06[a]")
    else:
        af = f"[0:a]aresample=48000,aformat=channel_layouts=stereo,afade=t=in:d=0.05,afade=t=out:st={dur - 0.06:.3f}:d=0.06[a]"
    cmd = ['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{off:.3f}', '-t', f'{dur:.3f}', '-i', src]
    cmd += ['-loop', '1', '-i', meter_png(v)] if v is not None else ['-f', 'lavfi', '-i', 'color=c=black:s=16x16']
    cmd += ['-filter_complex', vf + ';' + af, '-map', '[v]', '-map', '[a]', '-t', f'{dur:.3f}',
            '-c:v', 'libx264', '-preset', 'faster', '-crf', '19', '-pix_fmt', 'yuv420p', '-r', str(FPS),
            '-c:a', 'aac', '-b:a', '192k', '-ar', '48000', '-ac', '2', out + '.tmp.mp4']
    sh(cmd); os.replace(out + '.tmp.mp4', out)
    return out

def main(only=None):
    segs = resolve()
    # seed still for cards: Nick tongue-out frame (c72)
    seed = f'{OUT}/seed.png'
    if not os.path.exists(seed):
        k = C[72]; src, off = get_source(k['vod'], k['ws'] + 12, k['ws'] + 13)
        sh(['ffmpeg', '-y', '-loglevel', 'error', '-ss', f'{off:.2f}', '-i', src, '-frames:v', '1', seed])
    # prefetch sources in parallel
    clips = [(i, s) for i, s in enumerate(segs) if 'card' not in s]
    with cf.ThreadPoolExecutor(4) as ex: list(ex.map(lambda x: get_source(x[1]['vod'], x[1]['A'], x[1]['B']), clips))
    files = []
    def job(x):
        i, s = x
        if only is not None and i not in only: return
        if 'card' in s:
            p = f'{OUT}/seg_{i:03d}.mp4'
            if not os.path.exists(p):
                if s['card'] == 'day': day_card(s['day'], s['sub'], p, seed)
                elif s['card'] == 'title': title_card(p, seed)
                else: end_card(p, seed)
            return p
        return render_seg(i, s)
    with cf.ThreadPoolExecutor(3) as ex: files = list(ex.map(job, list(enumerate(segs))))
    if only is not None: return
    with open(f'{OUT}/concat.txt', 'w') as f:
        for p in files: f.write(f"file '{p}'\n")
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-f', 'concat', '-safe', '0', '-i', f'{OUT}/concat.txt', '-c', 'copy', f'{OUT}/joined.mp4'])
    sh(['ffmpeg', '-y', '-loglevel', 'error', '-i', f'{OUT}/joined.mp4', '-c:v', 'copy', '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', '48000',
        '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', f'{OUT}/FINAL.mp4'])
    print('done', f'{OUT}/FINAL.mp4')

if __name__ == '__main__':
    only = set(map(int, sys.argv[1:])) if len(sys.argv) > 1 else None
    main(only)
