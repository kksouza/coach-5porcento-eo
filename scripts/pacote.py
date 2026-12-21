"""Monta o ZIP por lista explícita, sem copiar arquivos de sessão."""
import json
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED

BASE = Path(__file__).resolve().parents[1]
PASTA = 'skills/coach-5porcento/'
TOPO = """---
name: coach-5porcento
description: "Use para preparar as Reflexões dos 5% do Fórum Shelters, revisar lacunas ou entregar a ficha HTML. Aceita voz e texto e oferece Modo desabafo independente quando solicitado no contexto do Coach 5%."
---

"""


def arquivos():
    manifesto = json.loads((BASE / 'plugin.json').read_text(encoding='utf-8'))
    interface = manifesto['extensions']['com.openai']['interface']
    legado = {k: manifesto[k] for k in ('name', 'version', 'description')}
    legado.update(interface=interface, skills='./skills', keywords=[])
    regras = (BASE / 'instrucoes-coach-5porcento.md').read_bytes()
    return {
        'plugin.json': (BASE / 'plugin.json').read_bytes(),
        '.codex-plugin/plugin.json': (json.dumps(legado, ensure_ascii=False, indent=2) + '\n').encode(),
        PASTA + 'SKILL.md': TOPO.encode() + regras,
        PASTA + 'instrucoes-coach-5porcento.txt': regras,
        PASTA + 'README.md': (BASE / 'README.md').read_bytes(),
        PASTA + 'ficha-5porcento-template.html': (BASE / 'ficha-5porcento-template.html').read_bytes(),
        PASTA + 'scripts/ficha.py': (BASE / 'scripts/ficha.py').read_bytes(),
    }


def montar(destino):
    with ZipFile(destino, 'w') as pacote:
        for nome, dados in arquivos().items():
            pacote.writestr(ZipInfo(nome), dados, compress_type=ZIP_DEFLATED)


if __name__ == '__main__':
    versao = json.loads((BASE / 'plugin.json').read_text(encoding='utf-8'))['version']
    destino = BASE / f'coach-5-shelters-{versao}.zip'
    montar(destino)
    print(destino.name)
