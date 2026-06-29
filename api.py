# api.py — COMPLETE FILE
import requests
import pandas as pd
import time

HEADERS = {
    "x-rapidapi-key" : "6ca26dbd63mshdcdf19df38acf77p191822jsne7fd86778162",
    "x-rapidapi-host": "cricbuzz-cricket.p.rapidapi.com",
    "Content-Type"   : "application/json"
}
BASE_URL = "https://cricbuzz-cricket.p.rapidapi.com"

def get_live_matches():
    try:
        data = requests.get(
            f"{BASE_URL}/matches/v1/live",
            headers=HEADERS, timeout=10
        ).json()
        matches = []
        for m in data.get("typeMatches", []):
            for s in m.get("seriesMatches", []):
                if "seriesAdWrapper" not in s:
                    continue
                for game in s["seriesAdWrapper"].get("matches", []):
                    info = game.get("matchInfo", {})
                    matches.append({
                        "match_id": info.get("matchId"),
                        "series"  : s["seriesAdWrapper"].get("seriesName",""),
                        "team1"   : info.get("team1",{}).get("teamName",""),
                        "team2"   : info.get("team2",{}).get("teamName",""),
                        "format"  : info.get("matchFormat",""),
                        "venue"   : info.get("venueInfo",{}).get("ground",""),
                        "city"    : info.get("venueInfo",{}).get("city",""),
                        "status"  : info.get("status",""),
                    })
        return pd.DataFrame(matches)
    except Exception as e:
        print(f"Error: {e}")
        return pd.DataFrame()

def get_scorecard(match_id):              # ✅ ADD THIS FUNCTION
    try:
        data = requests.get(
            f"{BASE_URL}/mcenter/v1/{match_id}/scard",
            headers=HEADERS, timeout=10
        ).json()
        if "scorecard" not in data:
            return pd.DataFrame(), pd.DataFrame()
        batting, bowling = [], []
        for innings in data["scorecard"]:
            team = innings.get("batteamname","")
            for p in innings.get("batsman",[]):
                try:
                    sr = float(str(p.get("strkrate",0)).replace("-","0"))
                except:
                    sr = 0.0
                batting.append({
                    "innings"  : innings.get("inningsid"),
                    "team"     : team,
                    "player"   : p.get("name",""),
                    "runs"     : p.get("runs", 0),
                    "balls"    : p.get("balls",0),
                    "4s"       : p.get("fours",0),
                    "6s"       : p.get("sixes",0),
                    "SR"       : sr,
                    "dismissal": p.get("outdec","not out"),
                })
            for p in innings.get("bowler",[]):
                try:
                    eco = float(str(p.get("economy",0)).replace("-","0"))
                except:
                    eco = 0.0
                bowling.append({
                    "innings": innings.get("inningsid"),
                    "team"   : team,
                    "player" : p.get("name",""),
                    "overs"  : p.get("overs",  0),
                    "wickets": p.get("wickets", 0),
                    "runs"   : p.get("runs",    0),
                    "economy": eco,
                })
        return pd.DataFrame(batting), pd.DataFrame(bowling)
    except Exception as e:
        print(f"Scorecard error: {e}")
        return pd.DataFrame(), pd.DataFrame()

def get_rankings(category="batsmen", fmt="odi"):
    try:
        data = requests.get(
            f"{BASE_URL}/stats/v1/rankings/{category}",
            headers=HEADERS,
            params={"formatType": fmt},
            timeout=10
        ).json()
        players = data.get("rank", [])
        return pd.DataFrame([{
            "rank"   : p.get("rank"),
            "player" : p.get("name"),
            "country": p.get("country"),
            "rating" : p.get("rating"),
        } for p in players[:10]])
    except:
        return pd.DataFrame()