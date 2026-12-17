"""Write a separate icon edition of an unsigned, verified EngTools XLAM."""
from pathlib import Path
import argparse,hashlib
from check_xlam import check,embed,need
if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__)
    args.add_argument('original',type=Path)
    args.add_argument('copy',type=Path)
    args.add_argument('sha256',help='Expected digest from the original build log')
    opts=args.parse_args()
    need(opts.copy.suffix.lower()=='.xlam' and not opts.copy.exists(),'Choose a new .xlam path')
    need(hashlib.sha256(opts.original.read_bytes()).hexdigest()==opts.sha256.lower(),'Unexpected input SHA-256')
    check(opts.original)
    embed(opts.original,opts.copy)
    print(opts.copy,hashlib.sha256(opts.copy.read_bytes()).hexdigest())
