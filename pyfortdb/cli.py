"""Command line tools for fortdb files."""
import argparse
import csv
from pathlib import Path

import numpy as np

from .fortdb import File, validate_file


def _open(path):
    return File(path)


def command_list(args):
    with _open(args.file) as db:
        for name in db.datasets:
            print(name)
    return 0


def command_info(args):
    with _open(args.file) as db:
        rows=db.summary()
        if args.dataset:
            rows=[db.info(args.dataset)]
        for info in rows:
            shape='x'.join(str(v) for v in info.shape) if info.shape else 'scalar'
            print(f'{info.name}\t{info.type_name}\t{shape}\t{info.size} bytes')
    return 0


def command_validate(args):
    issues=validate_file(args.file)
    if issues:
        for issue in issues:
            print(f'error: {issue}')
        return 1
    print(f'{args.file}: ok')
    return 0


def command_extract(args):
    output=Path(args.output)
    with _open(args.file) as db:
        value=db[args.dataset]
    if args.format=='npy':
        np.save(output,value)
    elif args.format=='csv':
        _write_csv(output,value)
    else:
        raise ValueError(f'unsupported extract format: {args.format}')
    return 0


def command_convert(args):
    output=Path(args.output)
    with _open(args.file) as db:
        if args.format=='npz':
            np.savez(output,**{name:db[name] for name in db.datasets})
        else:
            raise ValueError(f'unsupported convert format: {args.format}')
    return 0


def _write_csv(output,value):
    array=np.asarray(value)
    if array.ndim==0:
        rows=[[array.item()]]
    elif array.ndim==1:
        rows=[[item] for item in array.tolist()]
    elif array.ndim==2:
        rows=array.tolist()
    else:
        raise ValueError('CSV extraction supports only scalar, 1D, and 2D datasets')
    with output.open('w',newline='') as fobj:
        csv.writer(fobj).writerows(rows)


def build_parser():
    parser=argparse.ArgumentParser(description='Inspect, validate, and export fortdb binary files.')
    subparsers=parser.add_subparsers(dest='command',required=True)

    list_parser=subparsers.add_parser('list',help='List dataset names.')
    list_parser.add_argument('file')
    list_parser.set_defaults(func=command_list)

    info_parser=subparsers.add_parser('info',help='Show dataset metadata.')
    info_parser.add_argument('file')
    info_parser.add_argument('dataset',nargs='?')
    info_parser.set_defaults(func=command_info)

    validate_parser=subparsers.add_parser('validate',help='Validate a fortdb file.')
    validate_parser.add_argument('file')
    validate_parser.set_defaults(func=command_validate)

    extract_parser=subparsers.add_parser('extract',help='Extract one dataset.')
    extract_parser.add_argument('file')
    extract_parser.add_argument('dataset')
    extract_parser.add_argument('output')
    extract_parser.add_argument('--format',choices=('npy','csv'),default='npy')
    extract_parser.set_defaults(func=command_extract)

    convert_parser=subparsers.add_parser('convert',help='Convert all datasets to another container.')
    convert_parser.add_argument('file')
    convert_parser.add_argument('output')
    convert_parser.add_argument('--format',choices=('npz',),default='npz')
    convert_parser.set_defaults(func=command_convert)

    return parser


def main(argv=None):
    parser=build_parser()
    args=parser.parse_args(argv)
    return args.func(args)


if __name__=='__main__':
    raise SystemExit(main())
