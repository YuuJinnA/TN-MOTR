import argparse
import os
from pathlib import Path
import motmetrics as mm
from main import get_args_parser
from util.evaluation import Evaluator


def eval_seq(args, seq_num, data_val, predict_path):
    data_root = os.path.join(args.mot_path, data_val)
    # predict_path = os.path.join(predict_path, seq_num)
    result_filename = os.path.join(predict_path, '{}.txt'.format(seq_num))
    assert os.path.exists(result_filename), f"Result file {result_filename} does not exist!"
    # seq_name = os.path.join()
    evaluator = Evaluator(data_root, seq_num)
    accs = evaluator.eval_file(result_filename)
    return accs


if __name__ == '__main__':
    parser = argparse.ArgumentParser('MOTR evaluation script', parents=[get_args_parser()])
    args = parser.parse_args()
    if args.output_dir:
        Path(args.output_dir).mkdir(parents=True, exist_ok=True)

    data_val = 'DanceTrack/val'
    predict_path = args.exp_name
    data_path = os.path.join(args.mot_path, data_val)
    seq_nums = os.listdir(data_path)

    accs = []
    seqs = []

    for seq_num in seq_nums:
        print("solve {}".format(seq_num))
        accs.append(eval_seq(args=args, seq_num=seq_num, data_val=data_val, predict_path=predict_path))
        seqs.append(seq_num)
        # break

    metrics = mm.metrics.motchallenge_metrics
    mh = mm.metrics.create()
    summary = Evaluator.get_summary(accs, seqs, metrics)
    strsummary = mm.io.render_summary(
        summary,
        formatters=mh.formatters,
        namemap=mm.io.motchallenge_metric_names
    )
    print(strsummary)
    with open("eval_log.txt", 'a') as f:
        print(strsummary, file=f)
