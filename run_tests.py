"""Offline regression runner. No accounts or network required."""
import argparse
from pathlib import Path
import subprocess
import sys
import sqlite3
import runpy
import DouyinRelay as app

ROOT = Path(__file__).resolve().parent
TESTS = ROOT / "tests"

def check_rules():
    rows = [["a", str(i), t, "x"] for i,t in enumerate([100,130,160,161])]
    freq = app.Frequency()
    assert freq.classify(rows) == {"0":"skip","1":"skip","2":"warn","3":"skip"}
    assert freq.classify(rows) == {}
    assert app.Frequency().classify([*rows[:2], rows[3]])["3"] == "ai"
    monitor = app.Monitor.__new__(app.Monitor)
    monitor.db = sqlite3.connect(":memory:")
    monitor.db.execute("create table history(id text primary key,state text,ts integer)")
    assert monitor.reserve("test","pending")
    assert not monitor.reserve("test","pending")
    monitor.db.close()
    print("frequency and reservation OK")

def check_js():
    source = app.JS
    def part(first, last):
        start = source.index(first)
        return source[start:source.index(last,start)]
    rules = part(" const account=u", " let total=null,missing") + part(" const entries=nodes.map"," const empty=/暂无评论")
    fixture = (TESTS/"thread.js").read_text(encoding="utf-8")
    for command,code in [(["node","--check","-"],"("+source.replace("__DATA__","{}")+")"),
                         (["node","-"],fixture.replace("/* INSERT_APP_RULES */",rules))]:
        subprocess.run(command,input=code.encode("utf-8"),check=True)

if __name__ == "__main__":
    if not __debug__:
        sys.exit("Assertions required. Remove -O or PYTHONOPTIMIZE.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--no-gui",action="store_true")
    args = parser.parse_args()
    check_rules()
    check_js()
    for name in ["models","workflow","relay"] + ([] if args.no_gui else ["picker"]):
        runpy.run_path(str(TESTS/(name+".py")))
    print("PASS (GUI skipped)" if args.no_gui else "PASS (full offline suite)")
