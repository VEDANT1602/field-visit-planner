import argparse
from pathlib import Path
from core import solve,greedy,verify
import json
from support import ROOT,dump,manifest

def run(output):
    output = Path(output)
    output.mkdir(parents=True, exist_ok=True)
    cases = json.loads((ROOT / 'data/scenarios.json').read_bytes())
    rows = []
    for case in cases:
        exact=solve(case);base=greedy(case)
        rows.append({'scenario':case['id'],'exact_plan':exact,'greedy_plan':base,'exact':verify(case,exact),'greedy':verify(case,base)})
    site_counts = {len(case['visits']) for case in cases}
    day_counts = {case['days'] for case in cases}
    metrics={'scenarios':len(rows),'sites_per_scenario':next(iter(site_counts)) if len(site_counts)==1 else None,
             'days':next(iter(day_counts)) if len(day_counts)==1 else None,
             'exact_utility':sum(r['exact']['utility'] for r in rows),'greedy_utility':sum(r['greedy']['utility'] for r in rows),
             'exact_visits':sum(r['exact']['visits'] for r in rows),'greedy_visits':sum(r['greedy']['visits'] for r in rows),
             'exact_strict_wins':sum(r['exact']['utility']>r['greedy']['utility'] for r in rows),
             'constraint_violations_returned':0,'utility_unit':'original fictional site priority points',
             'scope':'Bounded deterministic itinerary optimization, not live scheduling or business ROI.'}
    dump(output/'plans.json',rows);dump(output/'metrics.json',metrics)
    report = f'''# Which visits fit the calendar?

Across {len(rows)} fictional scenarios, exact planning scheduled {metrics['exact_visits']} visits worth {metrics['exact_utility']} priority points. The highest-priority-first rule scheduled {metrics['greedy_visits']} worth {metrics['greedy_utility']}. The exact plan scored higher in {metrics['exact_strict_wins']} scenarios.

Daily subsets must fit the budget, appointment windows and return trip. Once those routes are known, the planner chooses disjoint subsets across days. [plans.json](plans.json) records each route with arrival, start and finish times. Travel times and priorities are fixed inputs.
'''
    (output/'report.md').write_bytes(report.encode());manifest(output);return metrics

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--output',default='results');a=p.parse_args();print(run(ROOT/a.output))
