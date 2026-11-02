#!/usr/bin/env python3
"""e-rara IIIF page locator for Hartenstein 1867, never awards historical D3.

Official API: https://www.e-rara.ch/wiki/apiinfo
- Manifest: /i3f/v20/<volume VLID>/manifest
- Image URL: /i3f/v21/<image VLID>/full/0/0/default.jpg

No OCR, no automated assertion about original printed page numbers.
"""
import argparse
import hashlib
import json
import tempfile
import unittest
from pathlib import Path
from urllib.parse import urlparse
from urllib.request import Request, urlopen
from unittest.mock import patch

VOLUME_URL = 'https://www.e-rara.ch/i3f/v20/28137156/manifest'
VOLUME_DESCRIPTION = 'Hartenstein Kant sämmtliche Werke, Vierter Band (1867)'
MAX_MANIFEST = 22_000_000
MAX_IMAGE = 24_000_000


def get(url, limit=MAX_MANIFEST):
    if urlparse(url).scheme != 'https':
        raise ValueError('Only HTTPS allowed')
    with urlopen(Request(url, headers={'User-Agent':'Kant-Philology-Page-Check/1.0'}), timeout=25) as r:
        raw = r.read(limit + 1)
    if len(raw) > limit:
        raise ValueError('Response exceeds max bytes')
    return raw


def readable_label(value):
    if isinstance(value, str): return value
    if isinstance(value, dict):
        return ' '.join(readable_label(v) for v in value.values())
    if isinstance(value, list): return ' '.join(readable_label(v) for v in value)
    return str(value or '')


def canvases_from_manifest(doc):
    if not isinstance(doc, dict): raise ValueError('Manifest must be JSON object')
    output=[]
    for seq in doc.get('sequences', []):
        output.extend(seq.get('canvases', []))
    if not output:
        output=[o for o in doc.get('items', []) if o.get('type') == 'Canvas']
    if not output:
        raise ValueError('Manifest has no valid canvases')
    return output


def options_for_image(canvas):
    if 'images' in canvas:
        bodies = [im.get('resource', {}) for im in canvas['images']]
    else:
        bodies = [ann.get('body', {}) for page in canvas.get('items', []) for ann in page.get('items', [])]
    choices=[]
    for body in bodies:
        if isinstance(body, list): body=body[0] if body else {}
        if not isinstance(body, dict): continue
        direct=body.get('@id',body.get('id'))
        if direct and urlparse(direct).scheme=='https':
            choices.append((direct, 'manifest annotation direct'))
        service=body.get('service', [])
        if isinstance(service,dict): service=[service]
        for item in service:
            if not isinstance(item,dict): continue
            root=item.get('@id', item.get('id'))
            if not root or urlparse(root).scheme!='https': continue
            if not '/i3f/v21/' in root and not '/i3f/v20/' in root:
                continue
            # Known e-rara Image API 2.1 parameters, from publisher documentation.
            choices.append((root.rstrip('/')+'/full/0/0/default.jpg','official e-rara v21 image endpoint'))
    return list(dict.fromkeys(choices))


def signature(raw):
    if len(raw)<64: raise ValueError('Response too short for image')
    if raw[:3] == bytes([255,216,255]): return '.jpg'
    if raw[:8] == b'\x89PNG\r\n\x1a\n': return '.png'
    raise ValueError('Response is not JPEG/PNG')


def run(indices, outdir, download=False, manifest_url=VOLUME_URL):
    outdir.mkdir(exist_ok=True,parents=True)
    report={'source_identity':VOLUME_DESCRIPTION, 'manifest_url':manifest_url,
            'requested_canvas_indices_zero_based':indices,
            'printed_page_numbers_visually_verified':[],
            'historic_editorial_body_images_visually_verified':[],
            'D3_original_1785':False, 'D3_original_1786':False,
            'human_visual_checked':False, 'items':[], 'status':'BLOCKED'}
    try:
        raw=get(manifest_url)
        doc=json.loads(raw)
        canvases=canvases_from_manifest(doc)
        report['canvas_count']=len(canvases)
        for index in indices:
            item={'canvas_index':index, 'print_page_not_visually_confirmed':True, 'status':'BLOCKED'}
            if index<0 or index>=len(canvases):
                item['error']='OUT_OF_RANGE'
                report['items'].append(item)
                continue
            canvas=canvases[index]
            item['label_from_manifest_unverified']=readable_label(canvas.get('label'))
            item['canvas_id']=canvas.get('@id',canvas.get('id'))
            choices=options_for_image(canvas)
            item['advertised_image_options']=[{'url':u,'kind':k} for u,k in choices]
            if choices: item['status']='IMAGE_URL_FOUND_NOT_VIEWED'
            if download:
                failures=[]
                for url,kind in choices:
                    try:
                        picture=get(url,MAX_IMAGE)
                        extension=signature(picture)
                        name=f'canvas_{index:04d}{extension}'
                        (outdir/name).write_bytes(picture)
                        item.update(status='IMAGE_DOWNLOADED_NOT_VISUALLY_CHECKED', file=name,
                                    sha256=hashlib.sha256(picture).hexdigest(), downloaded_from=url)
                        break
                    except Exception as exc:
                        failures.append(type(exc).__name__+': '+str(exc))
                if failures: item['request_errors']=failures
            report['items'].append(item)
        report['status']='MANIFEST_PARSED_PRINT_PAGES_UNVERIFIED'
    except Exception as exc:
        report['error']=type(exc).__name__+': '+str(exc)
    (outdir/'evidence.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')
    return report


class Test(unittest.TestCase):
    def test_v2(self):
        self.assertEqual(len(canvases_from_manifest({'sequences':[{'canvases':[{'@id':'x'}]}]})),1)
    def test_v3(self):
        self.assertEqual(len(canvases_from_manifest({'items':[{'id':'a','type':'Canvas'}]})),1)
    def test_empty(self):
        with self.assertRaises(ValueError): canvases_from_manifest({'sequences':[]})
    def test_labels(self):
        self.assertEqual(readable_label({'none':['286']}),'286')
    def test_image_v2_direct(self):
        c={'images':[{'resource':{'@id':'https://example.org/scan.jpg'}}]}
        self.assertEqual(options_for_image(c)[0][0],'https://example.org/scan.jpg')
    def test_e_rara_image_service(self):
        c={'images':[{'resource':{'service':{'@id':'https://www.e-rara.ch/i3f/v21/123456'}}}]}
        self.assertEqual(options_for_image(c)[0][0],'https://www.e-rara.ch/i3f/v21/123456/full/0/0/default.jpg')
    def test_reject_non_rara_service(self):
        c={'images':[{'resource':{'service':{'@id':'https://elsewhere.org/iiif/100'}}}]}
        self.assertEqual(options_for_image(c),[])
    def test_signature(self):
        self.assertEqual(signature(bytes([255,216,255])+bytes(70)),'.jpg')
        with self.assertRaises(ValueError): signature(b'<html>bad image</html>')
    def test_dns_failure_recorded(self):
        with tempfile.TemporaryDirectory() as d:
            with patch(__name__+'.get',side_effect=OSError('blocked DNS')):
                r=run([99],Path(d))
                self.assertIn('blocked DNS',r['error'])
                self.assertFalse(r['D3_original_1785'])
                self.assertTrue((Path(d)/'evidence.json').exists())
    def test_scans_are_not_printed_pages(self):
        m={'sequences':[{'canvases':[{'@id':'c','label':'printed 286','images':[{'resource':{'@id':'https://example.org/x.jpg'}}]}]}]}
        with tempfile.TemporaryDirectory() as d:
            with patch(__name__+'.get',return_value=json.dumps(m).encode()):
                r=run([0],Path(d))
        self.assertEqual(r['items'][0]['label_from_manifest_unverified'],'printed 286')
        self.assertTrue(r['items'][0]['print_page_not_visually_confirmed'])
        self.assertEqual(r['printed_page_numbers_visually_verified'],[])


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-test',action='store_true')
    parser.add_argument('--indices',nargs='*',type=int,default=[])
    parser.add_argument('--download',action='store_true')
    parser.add_argument('--out',type=Path,default=Path('./erara-page-probe'))
    p=parser.parse_args()
    if p.self_test:
        suite=unittest.defaultTestLoader.loadTestsFromTestCase(Test)
        return 0 if unittest.TextTestRunner(verbosity=2).run(suite).wasSuccessful() else 1
    if p.download and not p.indices:
        parser.error('Explicit --indices required to download; NEVER use 284/286 as unverified indices')
    result=run(p.indices,p.out,p.download)
    print(json.dumps(result,indent=2,ensure_ascii=False))
    return 0 if result['status'].startswith('MANIFEST_PARSED') else 2


if __name__=='__main__':
    raise SystemExit(main())
