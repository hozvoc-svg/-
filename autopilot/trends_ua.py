"""Free trend scout for the Ukrainian "incredible true stories" channel (YouTube Data API, key injected by the proxy).
Finds 10-20 Ukrainian Shorts from the last N days that beat their channel size, and pulls their top comments
so the night job can analyse WHY they work (hook, topic, emotion, what viewers argue about).
Usage: python3 autopilot/trends_ua.py [days=14] [top=20]  -> prints a report, writes /tmp/trends_ua.json"""
import json, sys, math, datetime, urllib.request, urllib.parse, urllib.error

API = 'https://www.googleapis.com/youtube/v3/'
def get(ep, **p):
    req = urllib.request.Request(API + ep + '?' + urllib.parse.urlencode(p), headers={'X-goog-api-key': 'dummy'})
    return json.load(urllib.request.urlopen(req, timeout=30))

days = int(sys.argv[1]) if len(sys.argv) > 1 else 14
top = int(sys.argv[2]) if len(sys.argv) > 2 else 20
since = (datetime.datetime.now(datetime.timezone.utc) - datetime.timedelta(days=days)).strftime('%Y-%m-%dT%H:%M:%SZ')
QUERIES = ['історія', 'україна історія', 'таємниці', 'загадка', 'неймовірна історія', 'реальна історія', 'вижив',
           'катастрофа', 'космос історія', 'як бренд', 'як компанія', 'шпигун', 'злочин історія', 'зникнення',
           'забута історія', 'секретний', 'срср таємниці', 'цікаві факти історія', 'біографія', 'трагедія']
ids = {}
for q in QUERIES:
    d = get('search', part='id', type='video', videoDuration='short', order='viewCount', maxResults=25, q=q,
            publishedAfter=since, relevanceLanguage='uk', regionCode='UA')
    for it in d.get('items', []): ids.setdefault(it['id']['videoId'], q)
vids = []; l = list(ids)
for k in range(0, len(l), 50): vids += get('videos', part='snippet,statistics,contentDetails', id=','.join(l[k:k + 50])).get('items', [])
chs = {}; cl = list({v['snippet']['channelId'] for v in vids})
for k in range(0, len(cl), 50):
    for c in get('channels', part='statistics', id=','.join(cl[k:k + 50])).get('items', []):
        chs[c['id']] = int(c['statistics'].get('subscriberCount', 0) or 0)
rows = []
for v in vids:
    sn = v['snippet']; st = v['statistics']; t = sn['title']
    lang = (sn.get('defaultAudioLanguage') or sn.get('defaultLanguage') or '')[:2]
    if lang == 'ru': continue
    if not (lang == 'uk' or any(ch in (t + sn.get('description', '')).lower() for ch in 'іїєґ')): continue
    views = int(st.get('viewCount', 0)); subs = chs.get(sn['channelId'], 0)
    if views < 20000: continue
    rows.append(dict(id=v['id'], title=t, desc=sn.get('description', '')[:300], channel=sn['channelTitle'], views=views,
                     subs=subs, ratio=round(views / max(subs, 1000), 1), likes=int(st.get('likeCount', 0)),
                     comments=int(st.get('commentCount', 0)), duration=v['contentDetails']['duration'],
                     published=sn['publishedAt'][:10], query=ids[v['id']],
                     thumb=sn['thumbnails'].get('high', sn['thumbnails'].get('default'))['url'],
                     url='https://www.youtube.com/shorts/' + v['id']))
rows.sort(key=lambda r: r['ratio'] * math.log10(r['views']), reverse=True)
rows = rows[:top]
for r in rows:
    try:
        d = get('commentThreads', part='snippet', videoId=r['id'], order='relevance', maxResults=8, textFormat='plainText')
        r['top_comments'] = [c['snippet']['topLevelComment']['snippet']['textDisplay'][:200] for c in d.get('items', [])]
    except urllib.error.HTTPError:
        r['top_comments'] = []
for r in rows:
    print(f"\n{r['ratio']}x | {r['views']:,} views | {r['subs']:,} subs | {r['duration']} | {r['published']} | {r['url']}")
    print('TITLE:', r['title'])
    if r['desc']: print('DESC:', r['desc'].replace('\n', ' ')[:200])
    for c in r['top_comments'][:5]: print('  💬', c.replace('\n', ' '))
json.dump(rows, open('/tmp/trends_ua.json', 'w'), ensure_ascii=False, indent=1)
print(f'\n{len(rows)} videos saved to /tmp/trends_ua.json (thumbnails: field "thumb", open them to study the covers)')
