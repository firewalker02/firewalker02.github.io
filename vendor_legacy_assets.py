"""Restore original artwork, not preview thumbnails. Uses only Python standard library."""
import argparse, hashlib, json, pathlib, urllib.request, urllib.parse, zipfile
root=pathlib.Path(__file__).resolve().parent/'assets'
manifest=json.loads((root/'legacy-manifest.json').read_text())
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--zip',type=pathlib.Path,help='Downloaded ZIP archive of the original repository')
parser.add_argument('--check',action='store_true',help='Verify all artwork matches original GitHub blobs without writing')
args=parser.parse_args()
sha_file=root/'legacy-shas.json'
shas=json.loads(sha_file.read_text())
def gitsha(data):return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
archive=zipfile.ZipFile(args.zip) if args.zip else None
failed=[]
for name,rel in manifest.items():
    target=root/name
    try:
        if args.check:
            if not target.is_file() or gitsha(target.read_bytes())!=shas[name]:raise ValueError('preview thumbnail or missing original')
        else:
            if archive:
                matches=[x for x in archive.namelist() if x.endswith('/public/'+rel) or x=='public/'+rel]
                if len(matches)!=1:raise ValueError('original archive entry not uniquely found')
                data=archive.read(matches[0])
            else:
                url='https://raw.githubusercontent.com/firewalker02/ursanne-portfolio/main/public/'+urllib.parse.quote(rel,safe='/')
                with urllib.request.urlopen(url,timeout=45) as r:data=r.read()
            if gitsha(data)!=shas[name]:raise ValueError('source bytes differ from verified GitHub blob')
            target.write_bytes(data)
        print('OK',name)
    except Exception as e:failed.append(name);print('FAILED',name,e)
if archive:archive.close()
if failed:raise SystemExit(f'{len(failed)} original assets not verified. Do not delete the old repository.')
print('All original artwork is verified and local.')
