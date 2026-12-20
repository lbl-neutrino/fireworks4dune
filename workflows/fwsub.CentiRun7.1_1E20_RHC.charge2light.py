#!/usr/bin/env python3

import argparse

from fireworks import LaunchPad, Workflow

from fw4dune_tasks import FwMaker


def make_workflow(i: int, fwm: FwMaker):
    fw_c2l = fwm.make_mc(i, 'Charge2Light', 'charge2light', category='c2l')

    fireworks = [fw_c2l]

    arrows = {}

    return Workflow(fireworks, arrows, name=f'WORKFLOW_C2L.{fwm.name}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--name', default='CentiRun7.1_1E20_RHC',
                    help='Number of (post-hadd) outputs to produce')
    ap.add_argument('--size', type=int, required=True,
                    help='Number of (post-hadd) outputs to produce')
    ap.add_argument('--start', type=int, default=0,
                    help='Starting index of output files')
    args = ap.parse_args()

    lpad = LaunchPad.auto_load()
    fwm = FwMaker(name=args.name, base_env_prefix=args.name, repo='SimFor2x2_v7')

    for i in range(args.start, args.start + args.size):
        wf = make_workflow(i, fwm)
        lpad.add_wf(wf)


if __name__ == '__main__':
    main()
