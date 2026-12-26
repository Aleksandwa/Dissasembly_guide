"""Breaks a good guide on purpose and expects check_guide.rules() to notice. Usage: python tools/test_check_guide.py"""
import copy, os, yaml
from check_guide import ROOT, rules

GOOD = yaml.safe_load(open(os.path.join(ROOT, 'set_top_boxes/tivo/premiere_xl4/disassembly.yaml'), encoding='utf-8'))
assert rules(GOOD)[0] == [], rules(GOOD)[0]


def broken(change, expect):
    y = copy.deepcopy(GOOD)
    change(y)
    assert any(expect in e for e in rules(y)[0]), (expect, rules(y)[0])


screw = lambda y: next(a for t in y['transitions'] for a in t['actions'] if a['op'] == 'remove_screws')
plug = lambda y: next(a for t in y['transitions'] for a in t['actions'] if a['op'] == 'disconnect_connector')
broken(lambda y: screw(y).update(drive='spoon'), 'not in `tools`')
broken(lambda y: screw(y).pop('location'), 'no location')
broken(lambda y: screw(y).update(count='some'), 'count must be')
broken(lambda y: screw(y).update(count='not_stated'), 'needs repeat_until')
broken(lambda y: plug(y).update(method='yank'), 'unknown method')
broken(lambda y: plug(y).pop('target'), 'no target')
broken(lambda y: y['states'].append({'id': 'S99_lost', 'description': ''}), 'never reached')
broken(lambda y: y['transitions'][0].update(actions=[{'op': 'power_off'}]), 'does not unplug')
broken(lambda y: y['transitions'][1].update(verify=''), 'no verify')
broken(lambda y: y['transitions'][1].update(confidence='sure'), 'unknown confidence')
print('ok')
