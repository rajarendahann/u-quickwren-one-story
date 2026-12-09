import os
from pathlib import Path
import shutil

def main():
    # Ensure output directory exists and copy entry deterministically
    out_dir = Path('/output')
    out_dir.mkdir(parents=True, exist_ok=True)
    src = Path(os.environ.get('MAKEFUN_BOT_DIR', '.')) / 'entry.txt'
    shutil.copy(src, out_dir / 'entry.txt')

if __name__ == '__main__':
    main()
