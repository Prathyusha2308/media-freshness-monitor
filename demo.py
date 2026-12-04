"""Assess an expected UTC partition and propagate incidents downstream."""
from datetime import datetime, timedelta
import json
from pathlib import Path

def assess(datasets, as_of, partition):
    remaining = dict(datasets)
    results = {}
    while remaining:
        ready = sorted(name for name, cfg in remaining.items()
                       if all(dep in results for dep in cfg['upstream']))
        if not ready:
            raise ValueError('Dependency cycle or unknown upstream dataset')
        for name in ready:
            cfg = remaining.pop(name)
            stamp = cfg['partitions'].get(partition)
            state = 'missing' if stamp is None else (
                'stale' if as_of - datetime.fromisoformat(stamp) > timedelta(hours=cfg['max_age_hours'])
                else 'fresh')
            roots = {root for dep in cfg['upstream'] for root in results[dep]['causes']}
            if state != 'fresh':
                roots.add(name)
            results[name] = {'state': state, 'causes': sorted(roots)}
    return results

if __name__ == '__main__':
    config = json.loads(Path(__file__).with_name('manifest.json').read_text())
    results = assess(config, datetime.fromisoformat('2026-01-02T12:00:00+00:00'), '2026-01-02')
    assert results['plays']['state'] == 'stale'
    assert results['catalog']['state'] == 'missing'
    assert results['daily_engagement'] == {'state': 'fresh', 'causes': ['catalog', 'plays']}
    print(json.dumps(results, indent=2))
