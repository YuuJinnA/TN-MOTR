# ------------------------------------------------------------------------
# Copyright (c) 2022 megvii-research. All Rights Reserved.
# ------------------------------------------------------------------------


from collections import defaultdict
from glob import glob
import json
import os
import cv2
import subprocess
from tqdm import tqdm


def get_color(i):
    return [(i * 23 * j + 43) % 255 for j in range(3)]


# with open("/home/kemove/backup/motrv2/datasets/MOT/det_db_oc_sort.json") as f:
with open("/home/kemove/backup/motrv2/datasets/MOT/det_db_motrv2.json") as f:
    det_db = json.load(f)


def process(trk_path, img_list, output="output.mp4"):
    h, w, _ = cv2.imread(img_list[0]).shape
    command = [
        "/usr/bin/ffmpeg",
        '-y',  # overwrite output file if it exists
        '-f', 'rawvideo',
        '-vcodec', 'rawvideo',
        '-s', f'{w}x{h}',  # size of one frame
        '-pix_fmt', 'bgr24',
        '-r', '20',  # frames per second
        '-i', '-',  # The imput comes from a pipe
        '-s', f'{w // 2 * 2}x{h // 2 * 2}',
        '-an',  # Tells FFMPEG not to expect any audio
        '-loglevel', 'error',
        '-crf', '26',
        '-pix_fmt', 'yuv420p'
    ]
    writing_process = subprocess.Popen(command + [output], stdin=subprocess.PIPE)

    tracklets = defaultdict(list)
    for line in open(trk_path):
        t, id, *xywhs = line.split(',')[:7]
        t, id = map(int, (t, id))
        x, y, w, h, s = map(float, xywhs)
        tracklets[t].append((id, *map(int, (x, y, x + w, y + h))))

    for i, path in enumerate(tqdm(sorted(img_list))):
        im = cv2.imread(path)
        data_path = '/home/kemove/backup/motrv2/datasets/MOT/'
        relative_path = os.path.relpath(path, data_path)
        # for det in det_db[relative_path.replace('.jpg', '.txt')]:
        #     x1, y1, w, h, _ = map(int, map(float, det.strip().split(',')))
        # im = cv2.rectangle(im, (x1, y1), (x1+w, y1+h), (255, 255, 255), 6)
        for j, x1, y1, x2, y2 in tracklets[i + 1]:
            im = cv2.rectangle(im, (x1, y1), (x2, y2), get_color(j), 4)
            im = cv2.putText(im, f"{j}", (x1 + 10, y1 + 30), cv2.FONT_HERSHEY_SIMPLEX, 1, get_color(j), 2)
        writing_process.stdin.write(im.tobytes())
    if writing_process.stdin:
        writing_process.stdin.close()
    writing_process.wait()


if __name__ == '__main__':
    # jobs = os.listdir("exps/motrv2/run4/tracker/")
    # exp_path = '../exps'
    # exp, target = 'DanceTrack', 'val'
    exp, target = 'MOT17', 'train'
    # exp, target = 'MOT20', 'train'
    exp_seq = 'run4'
    exp_path = f'../exps/motrv2/{exp_seq}/exps'
    tracker_path = os.path.join(exp_path, 'tracker')
    jobs = os.listdir(tracker_path)
    rank = int(os.environ.get('RLAUNCH_REPLICA', '0'))
    ws = int(os.environ.get('RLAUNCH_REPLICA_TOTAL', '1'))
    jobs = sorted(jobs)[rank::ws]

    prefix = "motr_trainval_demo"
    index = 1
    while os.path.exists(os.path.join(exp_path, f"{prefix}{index}")):
        index += 1
    output_dir = os.path.join(exp_path, f"{prefix}{index}")

    for seq in jobs:
        if not seq.endswith('.txt'):
            continue
        # trk_path = "exps/motrv2/run4/tracker/" + seq
        trk_path = os.path.join(tracker_path, seq)
        # trk_path = "/data/Dataset/mot/DanceTrack/val/dancetrack0010/gt/gt.txt"
        if exp == 'DanceTrack':
            img_list = glob(f"/home/kemove/backup/motrv2/datasets/MOT/DanceTrack/{target}/{seq[:-4]}/img1/*.jpg")
        elif exp == 'MOT17':
            print(seq)
            img_list = glob(f"/home/kemove/backup/motrv2/datasets/MOT/MOT17/{target}/{seq[:-4]}/img1/*.jpg")
        print(img_list)
        os.makedirs(output_dir, exist_ok=True)
        process(trk_path, img_list, f'{output_dir}/{seq[:-4]}.mp4')
        # break
