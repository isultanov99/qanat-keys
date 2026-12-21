"""Verify built MSKLC keyboard tables without installing the layouts (Windows x64)."""
from pathlib import Path
import ctypes as c
import hashlib
import json
import re
import struct
import tempfile
import zipfile

ROOT = Path(__file__).resolve().parents[1]
MODS = (0, 1, 2, 6, 7)


class Table(c.Structure):
    _fields_ = [('rows', c.c_void_p), ('mods', c.c_ubyte), ('stride', c.c_ubyte)]


class Keyboard(c.Structure):
    _fields_ = [(name, c.c_void_p) for name in
                ('modifiers', 'tables', 'dead', 'names', 'ext_names', 'dead_names', 'scans')]


def read_source(path):
    text = path.read_text(encoding='utf-16')
    block = text.split('\nLAYOUT', 1)[1].split('\nKEYNAME', 1)[0]
    result = []
    for line in block.splitlines():
        line = line.split('//', 1)[0].strip()
        if not re.match(r'^[0-9a-fA-F]{2}\s', line):
            continue
        fields = line.split()
        chars = [None if x == '-1' else (ord(x) if len(x) == 1 else int(x, 16))
                 for x in fields[3:8]]
        result.append((int(fields[0], 16), fields[1], chars))
    assert len(result) == 50, (path, len(result))
    return result


def read_dll(path):
    # The DLL is the bundled MSKLC output, loaded only into this verifier process.
    dll = c.WinDLL(str(path))
    descriptor = dll.KbdLayerDescriptor
    descriptor.restype = c.POINTER(Keyboard)
    kbd = descriptor().contents
    max_mod = c.c_ushort.from_address(kbd.modifiers + c.sizeof(c.c_void_p)).value
    assert max_mod < 32
    mod_numbers = c.string_at(kbd.modifiers + c.sizeof(c.c_void_p) + 2, max_mod + 1)
    scans = c.cast(kbd.scans, c.POINTER(c.c_ushort))
    chars = {}
    tables = c.cast(kbd.tables, c.POINTER(Table))
    for i in range(32):
        table = tables[i]
        if not table.rows:
            break
        assert 1 <= table.mods <= 16 and table.stride >= 2 + table.mods * 2
        for row_idx in range(512):
            row = c.string_at(table.rows + row_idx * table.stride, table.stride)
            vk = row[0]
            if not vk:
                break
            values = struct.unpack_from('<' + 'H' * table.mods, row, 2)
            if vk != 0xff:
                for mod in MODS:
                    n = mod_numbers[mod] if mod <= max_mod else 15
                    if n < table.mods:
                        chars[(vk, mod)] = values[n]
        else:
            raise AssertionError('Unterminated character table')
    else:
        raise AssertionError('Unterminated table list')
    return dll, chars, scans  # retain the library while pointers are in use


def verify(name):
    source = read_source(ROOT / 'src' / (name + '.klc'))
    package = ROOT / 'dist' / (name + '-windows.zip')
    with zipfile.ZipFile(package) as archive, tempfile.TemporaryDirectory() as temp:
        expected = f'{name}/amd64/{name}.dll'
        assert expected in archive.namelist(), expected
        assert f'{name}/setup.exe' in archive.namelist()
        for arch in ('i386', 'amd64', 'ia64', 'wow64'):
            assert f'{name}/{arch}/{name}.dll' in archive.namelist()
        dll_path = Path(temp) / (name + '.dll')
        dll_path.write_bytes(archive.read(expected))
        dll, actual, scans = read_dll(dll_path)
        defined = 0
        for scan, vk_name, values in source:
            vk = 0x6e if vk_name == 'DECIMAL' else scans[scan] & 0xff
            for mod, expected_char in zip(MODS, values):
                if expected_char is None:
                    continue  # MSKLC can synthesize default Ctrl translations.
                assert actual.get((vk, mod)) == expected_char, (
                    name, vk_name, mod, expected_char, actual.get((vk, mod)))
                defined += 1
        if name == 'LatAltGr':
            native_us_check(source, actual, scans)
            expected_extras = {65: 'äÄ', 79: 'öÖ', 85: 'üÜ', 67: 'çÇ',
                               83: 'şŞ', 71: 'ğĞ', 78: 'ñÑ', 73: 'ıİ'}
            for vk, pair in expected_extras.items():
                assert chr(actual[vk, 6]) + chr(actual[vk, 7]) == pair
            added = {vk for vk, mod in actual if mod in (6, 7) and actual[vk, mod] < 0xf000}
            assert added == set(expected_extras), added
        # Free before the temporary directory is removed (Windows locks loaded DLLs).
        free = c.WinDLL('kernel32').FreeLibrary
        free.argtypes = [c.c_void_p]
        assert free(dll._handle)
    return {'layout': name, 'source_keys': len(source), 'defined_characters_checked': defined,
            'zip_sha256': hashlib.sha256(package.read_bytes()).hexdigest()}


def native_us_check(source, actual, scans):
    u = c.WinDLL('user32', use_last_error=True)
    u.LoadKeyboardLayoutW.argtypes = [c.c_wchar_p, c.c_uint]
    u.LoadKeyboardLayoutW.restype = c.c_void_p
    u.ToUnicodeEx.argtypes = [c.c_uint, c.c_uint, c.POINTER(c.c_ubyte), c.c_wchar_p,
                              c.c_int, c.c_uint, c.c_void_p]
    hkl = u.LoadKeyboardLayoutW('00000409', 0x80)
    assert hkl
    for scan, name, _ in source:
        vk = 0x6e if name == 'DECIMAL' else scans[scan] & 0xff
        for mod in (0, 1, 2):
            state = (c.c_ubyte * 256)()
            if mod & 1: state[0x10] = 0x80
            if mod & 2: state[0x11] = 0x80
            buf = c.create_unicode_buffer(8)
            n = u.ToUnicodeEx(vk, scan, state, buf, 8, 4, hkl)
            expected = ord(buf[0]) if n == 1 else 0xf000
            assert actual.get((vk, mod), 0xf000) == expected, (
                'US baseline mismatch', name, mod, expected, actual.get((vk, mod)))


if __name__ == '__main__':
    assert c.sizeof(c.c_void_p) == 8, 'Use 64-bit Python on Windows'
    results = [verify(name) for name in ('TatAltGr', 'LatAltGr')]
    print(json.dumps({'result': 'PASS', 'layouts': results}, ensure_ascii=False, indent=2))
