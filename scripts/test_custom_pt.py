"""Offline regression checks for European Portuguese and supported Wi-Fi IDs."""
import importlib.util
import json
from pathlib import Path
import re
import subprocess
import sys
import tempfile
import unittest
import zipfile

ROOT = Path(__file__).resolve().parents[1]

class CustomPT(unittest.TestCase):
    def test_native_resources(self):
        with tempfile.TemporaryDirectory() as d:
            subprocess.run([sys.executable, str(ROOT/'src/idrive/make_aa_entry_resources.py'),d],check=True)
            with zipfile.ZipFile(Path(d)/'NbtAndroidAuto_ALL_Texts.zip') as archive:
                def texts(filename):
                    return dict(line.split('=',1) for line in archive.read(filename).decode('utf-8').splitlines())
                pt, en = texts('pt.txt'), texts('en-US.txt')
                self.assertEqual(set(pt),set(en))
                self.assertEqual(pt['100000'],'pt')
                self.assertEqual(pt['50'],'Definições')
                self.assertEqual(pt['235'],'Sistema')
                for i in [*range(70,79),67,68,69,79,109,110]:
                    self.assertTrue(pt[str(i)].startswith(' '*30))
                self.assertEqual(pt['183'],'Ganho de áudio: 0 dB')
                self.assertEqual(pt['164'],'Android Auto DPI: 100')
                self.assertEqual(pt['174'],'Android Auto DPI: 200')
    def test_web_translations(self):
        root=ROOT/'src/remote/lang'
        enkeys=set()
        for file in (root/'ro-RO').glob('*.json'):
            source=json.loads(file.read_text())
            pt=json.loads((root/'pt-PT'/file.name).read_text())
            self.assertEqual(set(source),set(pt))
            self.assertTrue(all(isinstance(x,str) and x for x in pt.values()))
            for k,v in pt.items():
                self.assertEqual(re.findall(r'%\d*d',source[k]),re.findall(r'%\d*d',v),(file.name,k))
            enkeys.update(pt)
        self.assertIn('Language',enkeys)
        self.assertIn('pt-PT',json.loads((root/'map.json').read_text()))
    def test_wifi(self):
        spec=importlib.util.spec_from_file_location('adapter',ROOT/'tools/check_wifi_adapter.py')
        adapter=importlib.util.module_from_spec(spec); spec.loader.exec_module(adapter)
        self.assertEqual(adapter.usb_id(r'USB\VID_2357&PID_011E&REV_0200'),'2357:011e')
        self.assertEqual(adapter.usb_id('2C4E:010A'),'2c4e:010a')
        self.assertEqual(len(adapter.SUPPORTED),4)
        self.assertNotIn('0000:0000',adapter.SUPPORTED)
        with self.assertRaises(ValueError): adapter.usb_id('T2UB Nano')

if __name__ == '__main__': unittest.main()
