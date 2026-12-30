#!/usr/bin/env python3
"""Ferramentas locais; não comunicam com o BMW e não criam firmware."""
import argparse
import hashlib
from pathlib import Path
import sys

MARKER = 'disable_aacp.txt'

def digest(path):
    h = hashlib.sha256()
    with Path(path).open('rb') as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b''):
            h.update(chunk)
    return h.hexdigest()

def recovery(folder):
    folder = Path(folder)
    if not folder.is_dir():
        raise ValueError('Escolha uma pasta existente na pen FAT32 dedicada.')
    if any(p.name.upper().startswith('UPD') and p.name.upper().endswith('.BIN')
           for p in folder.iterdir()):
        raise ValueError('Não misture a pen de recuperação com uma atualização.')
    if any(p.name.casefold() == MARKER.casefold() for p in folder.iterdir()):
        raise ValueError('Já existe um marcador; não será substituído.')
    with (folder / MARKER).open('xb'):
        pass
    return folder / MARKER

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    check = sub.add_parser('verificar', help='Calcular ou comparar SHA-256 de um ficheiro')
    check.add_argument('file', type=Path)
    check.add_argument('--sha256')
    rescue = sub.add_parser('recuperacao', help='Criar apenas o marcador vazio de emergência')
    rescue.add_argument('folder', type=Path)
    rescue.add_argument('--confirmar-pen-dedicada-fat32', action='store_true', required=True)
    args = parser.parse_args()
    try:
        if args.command == 'verificar':
            value = digest(args.file)
            print('SHA-256:', value)
            if args.sha256 and args.sha256.lower() != value:
                print('ERRO: SHA-256 não coincide.', file=sys.stderr)
                return 1
            print('A integridade não confirma autenticidade nem compatibilidade com o NBT.')
        else:
            print('Criado:', recovery(args.folder))
            print('A recuperação por USB ainda não está comprovada no carro; não é garantida.')
        return 0
    except (OSError, ValueError) as e:
        print('Erro:', e, file=sys.stderr)
        return 2

if __name__ == '__main__':
    sys.exit(main())
