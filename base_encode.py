#!/usr/bin/env python3
"""base_encode - Multi-base encoding."""
import sys,argparse,json,base64
ENCODERS={"16":(base64.b16encode,base64.b16decode),"32":(base64.b32encode,base64.b32decode),"64":(base64.b64encode,base64.b64decode),"85":(base64.b85encode,base64.b85decode)}
def main():
    p=argparse.ArgumentParser(description="Base encoder")
    p.add_argument("action",choices=["encode","decode"])
    p.add_argument("text");p.add_argument("--base",default="64",choices=["16","32","64","85"])
    args=p.parse_args()
    enc,dec=ENCODERS[args.base]
    if args.action=="encode":
        r=enc(args.text.encode()).decode()
        print(json.dumps({"input":args.text,"base":args.base,"encoded":r}))
    else:
        r=dec(args.text.encode()).decode()
        print(json.dumps({"input":args.text,"base":args.base,"decoded":r}))
if __name__=="__main__":main()
