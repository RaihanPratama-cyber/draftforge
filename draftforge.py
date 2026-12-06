"""DraftForge: Fearless Draft organizer + macro scouting for LoL coaches.
Stdlib only. Original champion archetypes, no Riot assets."""
from dataclasses import dataclass, field
from collections import Counter

ROLES=["top","jungle","mid","adc","support"]

@dataclass(frozen=True)
class Champion:
    name:str; role:str; damage:str; engage:int; scaling:int; early:int; counters:tuple=()
    def __post_init__(self):
        assert self.role in ROLES and self.damage in ("AD","AP","mixed")
        assert all(0<=v<=10 for v in (self.engage,self.scaling,self.early))

POOL=[Champion("Aegis Knight","top","AD",8,6,6,("Void Reaver",)),
Champion("Void Reaver","top","AP",4,9,5,("Stone Colossus",)),
Champion("Stone Colossus","top","mixed",9,7,4,("Aegis Knight",)),
Champion("Thorn Ranger","jungle","AD",5,6,9,("Mist Stalker",)),
Champion("Mist Stalker","jungle","AP",6,8,7,("Iron Warden",)),
Champion("Iron Warden","jungle","mixed",9,5,6,("Thorn Ranger",)),
Champion("Ember Mage","mid","AP",3,9,7,("Blade Dancer",)),
Champion("Blade Dancer","mid","AD",7,8,8,("Frost Oracle",)),
Champion("Frost Oracle","mid","AP",6,7,6,("Ember Mage",)),
Champion("Storm Archer","adc","AD",2,10,6,("Hex Gunner",)),
Champion("Hex Gunner","adc","mixed",4,8,8,("Tide Caller",)),
Champion("Tide Caller","adc","AP",5,9,5,("Storm Archer",)),
Champion("Dawn Guardian","support","AP",8,6,6,("Shadow Hook",)),
Champion("Shadow Hook","support","AD",10,4,9,("Wind Sage",)),
Champion("Wind Sage","support","AP",6,8,5,("Dawn Guardian",))]
BY={c.name:c for c in POOL}

@dataclass
class Series:
    """Fearless Draft: a champion picked in an earlier game is locked out."""
    played:list=field(default_factory=list)
    def locked(self): return {n for g in self.played for n in g}
    def available(self,role=None):
        return [c for c in POOL if c.name not in self.locked() and (role is None or c.role==role)]
    def record_game(self,blue,red):
        names=list(blue)+list(red)
        assert len(names)==10 and len(set(names))==10, "draft needs 10 unique champions"
        assert not (set(names)&self.locked()), "fearless lockout violated"
        for team in (blue,red):
            assert sorted(BY[n].role for n in team)==sorted(ROLES), "one champion per role"
        self.played.append(names)

def comp_score(team,enemy=()):
    cs=[BY[n] for n in team]
    dmg=Counter(c.damage for c in cs)
    balance=10-abs(dmg["AD"]-dmg["AP"])*2  # mixed counts for neither side
    engage=sum(c.engage for c in cs)/5
    scaling=sum(c.scaling for c in cs)/5
    early=sum(c.early for c in cs)/5
    counter=sum(1.5 for c in cs for e in enemy if e in c.counters)
    total=round(balance*2+engage*3+scaling*2.5+early*2.5+counter,1)
    notes=[]
    if dmg["AP"]==0: notes.append("all-AD: enemy armor stacking is free")
    if dmg["AD"]==0: notes.append("all-AP: enemy magic resist stacking is free")
    if engage<5: notes.append("low engage: hard to force fights when behind")
    if scaling>=8: notes.append("strong late game: play for three items")
    if early>=8: notes.append("strong early game: invade and snowball lanes")
    return {"score":total,"damage_mix":dict(dmg),"engage":round(engage,1),
            "scaling":round(scaling,1),"early":round(early,1),"notes":notes}

def recommend(series,role,enemy=(),top=3):
    """Rank available picks for a role against known enemy picks."""
    scored=[]
    for c in series.available(role):
        if c.name in enemy: continue
        s=c.engage+c.scaling+c.early+sum(4 for e in enemy if e in c.counters)
        scored.append((s,c.name))
    return sorted(scored,reverse=True)[:top]

def scout(matches):
    """Macro scouting: opponent tendencies from match records.
    matches: list of dicts {first_dragon:bool, first_herald:bool, avg_game_min:float, picks:[names]}"""
    n=len(matches); assert n>0
    picks=Counter(p for m in matches for p in m["picks"])
    return {"games":n,
      "first_dragon_rate":round(sum(m["first_dragon"] for m in matches)/n,2),
      "first_herald_rate":round(sum(m["first_herald"] for m in matches)/n,2),
      "avg_game_min":round(sum(m["avg_game_min"] for m in matches)/n,1),
      "comfort_picks":[p for p,c in picks.most_common(3) if c>=2]}

if __name__=="__main__":
    s=Series()
    blue=["Aegis Knight","Thorn Ranger","Ember Mage","Storm Archer","Dawn Guardian"]
    red=["Void Reaver","Mist Stalker","Blade Dancer","Hex Gunner","Shadow Hook"]
    print("Blue comp:",comp_score(blue,red))
    print("Red comp:",comp_score(red,blue))
    s.record_game(blue,red)
    print("Game 2 mid options vs Frost Oracle:",recommend(s,"mid",enemy=["Frost Oracle"]))
    print("Locked out game 2:",sorted(s.locked()))
    print("Scout:",scout([{"first_dragon":True,"first_herald":False,"avg_game_min":31.2,"picks":["Ember Mage","Storm Archer"]},
                           {"first_dragon":True,"first_herald":True,"avg_game_min":28.4,"picks":["Ember Mage","Hex Gunner"]},
                           {"first_dragon":False,"first_herald":True,"avg_game_min":35.0,"picks":["Blade Dancer","Storm Archer"]}]))
