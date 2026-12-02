import urllib.request,json
UA="Mozilla/5.0 (nofilmstudy data bot)"
for sp in ("nba","nfl"):
  u=f"https://api.actionnetwork.com/web/v2/scoreboard/publicbetting/{sp}?bookIds=15,30"
  d=json.load(urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=20))
  print("PROBE top keys",list(d)[:10]); gs=d.get("games") or []; print("PROBE games",len(gs))
  if gs:
    g=gs[0]; print("PROBE game keys",list(g.keys()))
    print("PROBE teams",json.dumps([{k:t.get(k) for k in ("id","full_name","display_name","abbr","location")} for t in g.get("teams",[])]))
    print("PROBE home",g.get("home_team_id"),g.get("start_time"))
    m=g.get("markets") or g.get("odds"); print("PROBE markets",json.dumps(m)[:2500])
