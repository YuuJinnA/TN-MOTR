import glob
import os
import json


def extract_bbox_by_frame(gt_path, target_frame):
    bbox_list = []
    with open(gt_path, 'r') as file:
        for line in file:
            parts = line.strip().split(',')
            frame_id = int(parts[0])
            if frame_id == target_frame:
                bb_left = parts[2]
                bb_top = parts[3]
                bb_width = parts[4]
                bb_height = parts[5]
                conf = parts[6]
                bbox_list.append(f"{bb_left},{bb_top},{bb_width},{bb_height},{conf}\n")
    return bbox_list


def gen_crowdhuman(db: str):
    data = {}
    with open(db, 'r', encoding='utf-8') as file:
        d = json.load(file)
    for key, value in d.items():
        if key.startswith('crowdhuman'):
            data[key] = value
    return data


def gen_mot17(root: str):
    target = ['train', 'test']
    for t in target:
        root_t = os.path.join(root, t)
        data = {}
        for folder in os.listdir(root_t):
            img = os.path.join(root_t, folder, 'img1')
            gt = os.path.join(root_t, folder, 'gt', 'gt.txt')
            print(f'is scanning {folder}')
            for index, img_name in enumerate(sorted(os.listdir(img))):
                key = f'MOT17/{target}/{folder}/img1/{img_name[:-4]}.txt'
                bbox_list = extract_bbox_by_frame(gt, index + 1)
                data[key] = bbox_list
    return data


def gen_mot20(root: str):
    target = ['train']
    for t in target:
        root_t = os.path.join(root, t)
        data = {}
        for folder in os.listdir(root_t):
            img = os.path.join(root_t, folder, 'img1')
            gt = os.path.join(root_t, folder, 'gt', 'gt.txt')
            print(f'is scanning {folder}')
            for index, img_name in enumerate(sorted(os.listdir(img))):
                key = f'MOT20/{target}/{folder}/img1/{img_name[:-4]}.txt'
                bbox_list = extract_bbox_by_frame(gt, index + 1)
                data[key] = bbox_list
    return data


def refine_db(root: str):
    db = os.path.join(root, 'det_db_motrv2.json')

    with open(db, "r", encoding="utf-8") as f:
        data = json.load(f)

    updated_data = {}
    for key, value in data.items():
        new_key = key.replace("MOT17/images", "MOT17") if key.startswith("MOT17/images") else key
        updated_data[new_key] = value
    return updated_data


if __name__ == '__main__':
    root = '../datasets/MOT/'
    old = os.path.join(root, 'det_db_mot.json')
    name = 'det_db_mot11.json'
    mot_dataset = os.listdir(root)

    with open(old, 'r', encoding='utf-8-sig') as f:
        mot = json.load(f)

    # if 'crowdhuman' in mot_dataset:
    #     print('正在处理crowdhuman')
    #     ch = gen_crowdhuman(os.path.join(root, 'det_db_motrv2.json'))
    #     mot = {**mot, **ch}
    # if 'MOT17' in mot_dataset:
    #     print('正在处理MOT17')
    #     mot17 = gen_mot17(os.path.join(root, 'MOT17'))
    #     mot = {**mot, **mot17}
    if 'MOT20' in mot_dataset:
        print('正在处理MOT20')
        mot20 = gen_mot20(os.path.join(root, 'MOT20'))
        print(mot20)
        mot = {**mot, **mot20}
    # new_db = refine_db(root)
    with open(os.path.join(root, name), 'w', encoding='utf-8') as f:
        json.dump(mot, f, ensure_ascii=False, separators=(',', ':'))
