#!/usr/bin/env python3

import argparse

from fireworks import LaunchPad, Workflow

from fw4dune_tasks import FwMaker


def make_workflow(i: int, fwm: FwMaker):
    # The pedestal recovery script is still named run_larnd_sim.sh
    fw = fwm.make_mc(i, 'LArND', 'larnd_v2', category='pdstl_gpu')

    fireworks = [fw]

    arrows = {}

    return Workflow(fireworks, arrows, name=f'WORKFLOW_PR.{fwm.name}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--name', default='SPINE_train_ND_2610')
    ap.add_argument('--size', type=int, default=10000,
                    help='Number of (post-hadd) outputs to produce')
    ap.add_argument('--start', type=int, default=0,
                    help='Starting index of output files')
    args = ap.parse_args()

    lpad = LaunchPad.auto_load()
    fwm = FwMaker(name=args.name, base_env_prefix=args.name, repo='SPINETrainForNDLAr_v1')

    for i in range(args.start, args.start + args.size):
        wf = make_workflow(i, fwm)
        lpad.add_wf(wf)


if __name__ == '__main__':
    main()
