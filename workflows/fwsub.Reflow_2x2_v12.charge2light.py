#!/usr/bin/env python3

import argparse
import json

from fireworks import Workflow, LaunchPad

from fw4dune_tasks import FwMaker


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('-n', '--name', required=True, help='e.g. Reflow_2x2_v12')
    ap.add_argument('-i', '--inputs-json', required=True,
                    help='JSON file from ndlar_reflow/gen_input_list.py')
    args = ap.parse_args()

    lpad = LaunchPad.auto_load()

    fwm = FwMaker(args.name, 'ND_Production', args.name)

    with open(args.inputs_json) as f:
        envs: list[dict[str, str]] = json.load(f)

    for env in envs:
        fw_charge2light = fwm.make(env, 'Charge2Light', 'charge2light',
                                   category='c2l')
        fireworks = [fw_charge2light]
        arrows = {}
        wf = Workflow(fireworks, arrows, name='REFLOW_C2L')
        lpad.add_wf(wf)


if __name__ == '__main__':
    main()
