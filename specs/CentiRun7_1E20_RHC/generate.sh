#!/usr/bin/env bash

for f in ALL.*.jinja2; do
    minijinja-cli $f > $(basename $f .jinja2)
done
