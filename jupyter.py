from notebook.notebookapp import main

import sys


if __name__ == '__main__':
    args = [
        '--notebook-dir',
        '~/work/vehicle/scratch'
    ]
    sys.exit(main(args))