#!/usr/bin/env bash

source admin/load_fireworks.sh

name=Reflow_2x2_v12
inputs=/pscratch/sd/d/dunepro/mkramer/install/Reflow_2x2_v12/inputs.2x2.golden.json

scripts/load_yaml.py specs/Reflow_v4.yaml specs/Reflow_2x2/ALL.Reflow_2x2.yaml

workflows/fwsub.reflow_centralized.py --name "$name" --inputs-json "$inputs"
