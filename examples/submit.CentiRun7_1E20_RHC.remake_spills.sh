#!/usr/bin/env bash

source admin/load_fireworks.sh

name=CentiRun7_1E20_RHC

scripts/load_yaml.py --replace specs/SimFor2x2_v7.yaml specs/$name/*.yaml

workflows/fwsub.$name.remake_spills.py --nu --size 10000
workflows/fwsub.$name.remake_spills.py --rock --size 10000
workflows/fwsub.$name.remake_spills.py --spill --size 10000
