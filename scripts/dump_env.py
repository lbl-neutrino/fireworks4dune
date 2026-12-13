#!/usr/bin/env python3

import argparse

from fireworks.core.launchpad import LaunchPad
from pymongo.database import Database


def get_fw_env(db: Database, query: dict) -> dict:
    env = {}

    fws = db['fireworks']
    fw_spec = fws.find_one(query)['spec']

    if 'base_env' in fw_spec:
        base_env = db['base_envs'].find_one({'name': fw_spec['base_env']})
        assert type(base_env) is dict
        for k, v in base_env['env'].items():
            # transform lists into space-delimited strings
            if isinstance(v, list):
                env[k] = ' '.join(v)
            else:
                env[k] = v

    if 'env' in fw_spec:
        assert type(fw_spec['env']) is dict
        env |= fw_spec['env']

    return env


def dump_env(env: dict):
    for k, v in env.items():
        print(f'export {k}={v}')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('id', type=int)
    args = ap.parse_args()

    lpad = LaunchPad.auto_load()
    db = lpad.connection[lpad.name]

    query = {'fw_id': args.id}
    env = get_fw_env(db, query)
    dump_env(env)


if __name__ == '__main__':
    main()
