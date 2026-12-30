"""Testes offline, sem acesso ao carro ou a unidades reais."""
import hashlib
import importlib.util
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT / file)
    obj = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(obj)
    return obj

m = load('installer', 'installer/nbt_aa_installer.py')
usb = load('usb_tool', 'tools/club18_usb.py')

class Club18(unittest.TestCase):
    def test_translation(self):
        self.assertEqual(set(m.T), set(m.PT))
        for key in m.T:
            self.assertEqual(m.T[key][1].count('%s'), m.PT[key].count('%s'), key)
        with patch.dict(os.environ, {'CLUB18_LANG':'pt-PT'}):
            self.assertEqual(m.tr('method_usb'), 'Pen USB')
        with patch.dict(os.environ, {'CLUB18_LANG':'en'}):
            self.assertEqual(m.tr('method_usb'), 'USB stick')
    def test_recovery(self):
        with tempfile.TemporaryDirectory() as loc:
            p = Path(loc)
            self.assertEqual(usb.recovery(p).read_bytes(), b'')
            with self.assertRaises(ValueError):
                usb.recovery(p)
    def test_recovery_collision(self):
        with tempfile.TemporaryDirectory() as loc:
            p = Path(loc)
            (p/'upd12345.bin').write_bytes(b'test')
            with self.assertRaises(ValueError):
                usb.recovery(p)
            self.assertFalse((p/usb.MARKER).exists())
    def test_hash(self):
        with tempfile.TemporaryDirectory() as loc:
            file = Path(loc)/'sample.bin'
            file.write_bytes(b'abc')
            self.assertEqual(usb.digest(file), hashlib.sha256(b'abc').hexdigest())
    def test_installer_rejects_recovery(self):
        with tempfile.TemporaryDirectory() as loc:
            usb.recovery(loc)
            with self.assertRaises(m.InstallError):
                m.write_usb_update(loc, {}, action='uninstall')
    def test_installer_rejects_other_update(self):
        with tempfile.TemporaryDirectory() as loc:
            (Path(loc)/'UPD99999.BIN').write_bytes(b'old')
            with self.assertRaises(m.InstallError):
                m.write_usb_update(loc, {}, action='uninstall')
            self.assertEqual((Path(loc)/'UPD99999.BIN').read_bytes(), b'old')
    def test_installer_writes_uninstall_to_temp_only(self):
        with tempfile.TemporaryDirectory() as loc:
            file = m.write_usb_update(loc, {}, action='uninstall')
            self.assertEqual(file.read_bytes(), m.build_swip_update({}, action='uninstall'))
    def test_invalid_action(self):
        with tempfile.TemporaryDirectory() as loc:
            with self.assertRaises(m.InstallError):
                m.write_usb_update(loc, {}, action='typo')
    def test_not_fat32(self):
        with tempfile.TemporaryDirectory() as loc:
            with patch.object(m,'_windows_drive_root', return_value='X:'), patch.object(m,'check_drive',return_value=(loc, {'fs':'NTFS','free':100000})):
                with self.assertRaises(m.InstallError):
                    m.write_usb_update(loc, {}, action='uninstall')
    def test_insufficient_space(self):
        with tempfile.TemporaryDirectory() as loc:
            with patch.object(m,'check_drive',return_value=(loc, {'fs':'FAT32','free':1})):
                with self.assertRaises(m.InstallError):
                    m.write_usb_update(loc, {}, action='uninstall')
if __name__ == '__main__':
    unittest.main(verbosity=2)
