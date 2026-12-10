#!/usr/bin/env python3

import argparse

from fireworks import LaunchPad, Workflow

from fw4dune_tasks import FwMaker


def make_workflow(i: int, fwm: FwMaker):
    fw_larnd = fwm.make_mc(i, 'LArND', 'larnd', category='gpu_long')
    fw_flow = fwm.make_mc(i, 'Flow', 'flow', category='cpu_highmem')
    fw_flow2supera = fwm.make_mc(i, 'Flow2Supera', 'flow2supera', category='cpu')
    fw_spine = fwm.make_mc(i, 'Spine_SpineProd', 'spine', category='gpu')
    fw_flow2root = fwm.make_mc(i, 'Flow2root', 'flow2root', category='cpu_highmem')
    fw_pandora = fwm.make_mc(i, 'Pandora', 'pandora', category='cpu')
    fw_cafmaker = fwm.make_mc(i, 'CAFmaker','caf', category='cpu')

    fireworks = [fw_larnd, fw_flow,
                 fw_flow2supera, fw_spine,
                 fw_flow2root, fw_pandora,
                 fw_cafmaker]

    arrows = {fw_larnd: [fw_flow],
              fw_flow: [fw_flow2supera, fw_flow2root],
              fw_flow2supera: [fw_spine],
              fw_flow2root: [fw_pandora],
              fw_spine: [fw_cafmaker],
              fw_pandora: [fw_cafmaker]}

    return Workflow(fireworks, arrows, name=f'WORKFLOW.{fwm.name}')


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
