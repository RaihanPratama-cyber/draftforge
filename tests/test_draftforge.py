import sys,pathlib
sys.path.insert(0,str(pathlib.Path(__file__).parent.parent))
from draftforge import *
try:
 import pytest
except ImportError:
 class _P:
  class raises:
   def __init__(self,e):self.e=e
   def __enter__(self):return self
   def __exit__(self,*a):return a[0] is not None and issubclass(a[0],self.e)
 pytest=_P()
BLUE=["Aegis Knight","Thorn Ranger","Ember Mage","Storm Archer","Dawn Guardian"]
RED=["Void Reaver","Mist Stalker","Blade Dancer","Hex Gunner","Shadow Hook"]
def test_pool_roles(): assert all(sum(c.role==r for c in POOL)==3 for r in ROLES)
def test_comp_score_range():
    r=comp_score(BLUE,RED); assert 0<r["score"]<=120 and r["damage_mix"]
def test_all_ad_warning():
    team=["Aegis Knight","Thorn Ranger","Blade Dancer","Storm Archer","Shadow Hook"]
    assert any("all-AD" in n for n in comp_score(team)["notes"])
def test_fearless_lockout():
    s=Series(); s.record_game(BLUE,RED)
    assert "Ember Mage" in s.locked()
    assert all(c.name!="Ember Mage" for c in s.available("mid"))
def test_fearless_rejects_repick():
    s=Series(); s.record_game(BLUE,RED)
    with pytest.raises(AssertionError):
        s.record_game(BLUE,["Stone Colossus","Iron Warden","Frost Oracle","Tide Caller","Wind Sage"])
def test_role_coverage_enforced():
    s=Series()
    with pytest.raises(AssertionError):
        s.record_game(["Aegis Knight"]*5,RED)
def test_recommend_excludes_locked_and_ranks_counter():
    s=Series()
    rec=recommend(s,"mid",enemy=["Frost Oracle"])
    assert rec and rec[0][1]=="Blade Dancer"  # counters Frost Oracle
    s.record_game(BLUE,RED)
    assert recommend(s,"mid",enemy=["Frost Oracle"])==[]  # fearless exhausts mid pool
def test_scout_rates():
    r=scout([{"first_dragon":True,"first_herald":False,"avg_game_min":30,"picks":["Ember Mage"]},
             {"first_dragon":True,"first_herald":True,"avg_game_min":34,"picks":["Ember Mage"]}])
    assert r["first_dragon_rate"]==1.0 and r["avg_game_min"]==32.0 and r["comfort_picks"]==["Ember Mage"]
def test_counter_bonus():
    assert comp_score(["Blade Dancer","Aegis Knight","Thorn Ranger","Storm Archer","Dawn Guardian"],["Frost Oracle"])["score"]>comp_score(["Blade Dancer","Aegis Knight","Thorn Ranger","Storm Archer","Dawn Guardian"])["score"]
