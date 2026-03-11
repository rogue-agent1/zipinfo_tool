#!/usr/bin/env python3
"""zipinfo_tool - ZIP file inspector. Zero deps."""
import sys,zipfile,datetime
def main():
    if len(sys.argv)<2:print('Usage: zipinfo_tool.py <file.zip>');sys.exit(1)
    with zipfile.ZipFile(sys.argv[1]) as zf:
        total=comp=0
        for i in zf.infolist():
            dt=datetime.datetime(*i.date_time)
            ratio=(1-i.compress_size/i.file_size)*100 if i.file_size else 0
            print(f'{i.file_size:>10,}  {ratio:4.0f}%  {dt:%Y-%m-%d %H:%M}  {i.filename}')
            total+=i.file_size;comp+=i.compress_size
        print(f'\nTotal: {total:,} → {comp:,} bytes ({(1-comp/total)*100:.0f}% saved)' if total else '')
if __name__=='__main__':main()
