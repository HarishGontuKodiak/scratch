from notebook.notebookapp import main

import sys
from pathlib import Path


if __name__ == '__main__':
    args = [
        '--notebook-dir',
        f'{Path.home()}/work/vehicle/scratch'
    ]
    sys.exit(main(args))