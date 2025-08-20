#!/usr/bin/env bash

RUN_IDENTIFIER=$1

python TrackEval/scripts/run_custom_dataset.py --config_path TrackEval/configs/DanceTrack.yaml
#python TrackEval/scripts/run_custom_dataset.py --config_path TrackEval/configs/MOT17_train.yaml
#python TrackEval/scripts/run_custom_dataset.py --config_path TrackEval/configs/MOT17_train.yaml
