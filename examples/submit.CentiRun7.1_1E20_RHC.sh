#!/usr/bin/env bash

source admin/load_fireworks.sh

name=CentiRun7.1_1E20_RHC

scripts/load_yaml.py --replace specs/SimFor2x2_v7.yaml specs/CentiRun7_1E20_RHC/ALL.$name.yaml

workflows/fwsub.$name.py --size 10000
