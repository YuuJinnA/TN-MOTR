# ------------------------------------------------------------------------
# Copyright (c) 2022 megvii-research. All Rights Reserved.
# ------------------------------------------------------------------------
import os.path
from glob import glob
import json
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

from tqdm import tqdm

det_db = {}
to_cache = []
root = '../datasets'
for file in glob(f"{root}/MOT/crowdhuman/Images/*.txt"):
    to_cache.append(file)
    print(file)

for file in glob(f"{root}/MOT/DanceTrack/*/*/img1/*.txt"):
    to_cache.append(file)

for file in glob(f"{root}/MOT/MOT17/images/*/*/img1/*.txt"):
    to_cache.append(file)

for file in glob(f"{root}/MOT/MOT20/train/*/img1/*.txt"):
    to_cache.append(file)

for file in glob(f"{root}/MOT/HIE20/train/*/img1/*.txt"):
    to_cache.append(file)

pbar = tqdm(total=len(to_cache))

mutex = Lock()
def cache(file):
    with open(file) as f:
        tmp = [l for l in f]
    with mutex:
        det_db[file] = tmp
        pbar.update()

with ThreadPoolExecutor(max_workers=48) as exe:
    for file in to_cache:
        exe.submit(cache, file)

print(os.path.abspath(f'{root}/MOT/det_db_oc_sort_full.json'))
with open(f"{root}/MOT/det_db_oc_sort_full.json", 'w') as f:
    json.dump(det_db, f)

