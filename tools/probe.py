import urllib.request,re
UA="Mozilla/5.0 (nofilmstudy data bot)"
U=["https://vsin.com/betting-splits/","https://data.vsin.com/betting-splits/?bookid=dk&view=nba",
"https://www.actionnetwork.com/nba/public-betting","https://www.sportsbettingdime.com/nba/public-betting-trends/",
"https://www.scoresandodds.com/nba/consensus-picks","https://www.covers.com/sports/nba/matchups",
"https://api.actionnetwork.com/web/v2/scoreboard/publicbetting/nba?bookIds=15,30","https://api.actionnetwork.com/web/v1/scoreboard/nba?bookIds=15&period=game"]
for u in U:
  try:
    with urllib.request.urlopen(urllib.request.Request(u,headers={"User-Agent":UA}),timeout=20) as r:
      b=r.read().decode('utf-8','ignore');print("PROBE",r.status,len(b),len(re.findall(r'\d{1,3}%',b)),u)
      for k in ("public","handle","money_","bets_","tickets"): print("   ",k,b.count(k))
  except Exception as e: print("PROBE ERR",str(e)[:70],u)
