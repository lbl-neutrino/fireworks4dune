#!/usr/bin/env python3

import argparse

from fireworks import LaunchPad, Workflow

from fw4dune_tasks import FwMaker

NAME = 'CentiRun7_1E20_RHC'
REPO = 'SimFor2x2_v7'
HADD_FACTOR = 10


def make_upstream_workflow(tag: str, i: int, fwm: FwMaker):
    fw_hadd = fwm.make_mc(i, 'Hadd', f'edep.{tag}.hadd', category='hadd')

    fireworks = [fw_hadd]

    arrows = {}

    return Workflow(fireworks, arrows, name=f'WORKFLOW.{NAME}.{tag}')


def make_downstream_workflow(i: int, fwm: FwMaker):
    fw_spill = fwm.make_mc(i, 'SpillBuild', 'spill', category='spill')
    fw_convert2h5 = fwm.make_mc(i, 'Convert2H5', 'convert2h5', category='c2h5')

    fireworks = [fw_spill, fw_convert2h5]

    arrows = {fw_spill: [fw_convert2h5]}

    return Workflow(fireworks, arrows, name=f'WORKFLOW.{NAME}.spill')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--size', type=int, required=True,
                    help='Number of (post-hadd) outputs to produce')
    ap.add_argument('--start', type=int, default=0,
                    help='Starting index of output files')
    ap.add_argument('--nu', action='store_true')
    ap.add_argument('--rock', action='store_true')
    ap.add_argument('--spill', action='store_true')
    args = ap.parse_args()

    if sum([int(args.nu), int(args.rock), int(args.spill)]) != 1:
        raise RuntimeError('Please specify ONE of --nu, --rock, or --spill')

    lpad = LaunchPad.auto_load()
    fwm = FwMaker(name=NAME, base_env_prefix=NAME, repo=REPO)

    for i in range(args.start, args.start + args.size):
        if args.nu:
            wf = make_upstream_workflow('nu', i, fwm)
        elif args.rock:
            wf = make_upstream_workflow('rock', i, fwm)
        else:
            wf = make_downstream_workflow(i, fwm)

        lpad.add_wf(wf)


if __name__ == '__main__':
    main()
