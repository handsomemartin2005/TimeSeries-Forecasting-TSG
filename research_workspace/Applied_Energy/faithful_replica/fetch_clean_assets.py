from pathlib import Path
import urllib.request,urllib.parse,json,concurrent.futures
BASE=Path(__file__).resolve().parent/'assets'/'clean'
BASE.mkdir(exist_ok=True)
urls={
 'flaticon_weather':'https://www.flaticon.com/search?word=partly%20cloudy',
 'weather_svg':'https://raw.githubusercontent.com/basmilius/weather-icons/dev/production/fill/svg/partly-cloudy-day.svg',
 'weather_license':'https://raw.githubusercontent.com/basmilius/weather-icons/dev/LICENSE',
 'nasa_cloud_search':'https://images-api.nasa.gov/search?q=cumulus%20clouds&media_type=image&page_size=15',
 'commons_cloud_search':'https://commons.wikimedia.org/w/api.php?action=query&generator=search&gsrsearch=File%3ACumulus%20clouds&gsrnamespace=6&gsrlimit=5&prop=imageinfo&iiprop=url%7Cextmetadata&iiurlwidth=900&format=json',
}
def get(k,url):
 try:
  req=urllib.request.Request(url,headers={'User-Agent':'Mozilla/5.0 (diagram-asset-research)'})
  with urllib.request.urlopen(req,timeout=22) as response: body=response.read()
  suffix='.json' if 'search' in k else '.svg' if k.endswith('svg') else '.txt'
  (BASE/(k+suffix)).write_bytes(body)
  return {'key':k,'url':url,'ok':True,'bytes':len(body)}
 except Exception as ex:return {'key':k,'url':url,'ok':False,'error':str(ex)}
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as ex:
 results=list(ex.map(lambda kv:get(*kv),urls.items()))
(BASE/'retrieval_log.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results,ensure_ascii=False,indent=2))
if (BASE/'nasa_cloud_search.json').exists():
 j=json.loads((BASE/'nasa_cloud_search.json').read_text())
 for it in j.get('collection',{}).get('items',[])[:15]:
  d=it.get('data',[{}])[0]
  print(json.dumps({'id':d.get('nasa_id'),'title':d.get('title'),'description':d.get('description','')[:800],'links':it.get('links'),'href':it.get('href')},ensure_ascii=False))
