"""Preenchimento local, sem rede nem armazenamento. Use render(respostas).

Passe um dicionário plano de strings com as chaves de CAMPOS, mais nome e
data opcionais. Notas e prioridades também aceitam números. Use a data da
ficha, não a do último Fórum. Omita respostas ausentes.
"""
from decimal import Decimal
from html import escape
from pathlib import Path
import re

MODELO = Path(__file__).resolve().parents[1] / 'ficha-5porcento-template.html'
DIMENSOES = ('fisica', 'mental', 'financas', 'amigos')
AREAS = ('trabalho', 'familia', 'pessoal')
CAMPOS = (
    [f'{d}_{c}' for d in DIMENSOES for c in ('nota', 'motivo')]
    + [f'{a}_{c}' for a in AREAS for c in
       ('manchete', 'prioridade', 'sentimentos', 'causa', 'significancia')]
    + ['decisao', 'compartilhar', 'conversa', 'fingindo', 'energia',
       'conquista', 'futuro', 'deep_dive', 'temas']
)
# O modelo tem espaços reservados com &nbsp; nas notas e prioridades.
ALVOS = re.compile(
    r'(<span class="(?:v|why)">|<i>|Prioridade: <b>|'
    r'<div class="ans (?:feelings|context|signif)" data-col="[^"]+">|'
    r'<div class="answer">)(&nbsp;|)(?=</)'
)


def render(respostas):
    """Retorna o HTML da ficha. Não cria arquivo, log nem respostas inferidas."""
    if set(respostas).difference(CAMPOS, {'nome', 'data'}):
        raise ValueError('Campo desconhecido')
    textos = {}
    ranking = set()
    for campo, valor in respostas.items():
        if valor is None or valor == '':
            continue
        if campo.endswith('_nota'):
            if isinstance(valor, bool) or not re.fullmatch(r'[0-9]+([,.][0-9]+)?', str(valor)):
                raise ValueError('Nota inválida')
            if not 0 <= Decimal(str(valor).replace(',', '.')) <= 10:
                raise ValueError('Nota fora da escala')
        elif campo.endswith('_prioridade'):
            if str(valor) not in ('1', '2', '3') or str(valor) in ranking:
                raise ValueError('Prioridade inválida ou repetida')
            ranking.add(str(valor))
        elif not isinstance(valor, str):
            raise ValueError('Resposta deve ser texto')
        textos[campo] = escape(str(valor))

    original = MODELO.read_text(encoding='utf-8')
    if len(ALVOS.findall(original)) != len(CAMPOS):
        raise ValueError('O modelo mudou. Confira os campos antes de preencher.')
    chaves = iter(CAMPOS)

    def inserir(match):
        return match[1] + textos.get(next(chaves), match[2])

    # Substitua os dois cabeçalhos antes de inserir conteúdo do participante.
    nome = textos.get('nome', '')
    data = textos.get('data', '')
    titulos = {'NOME — DATA': f'{nome} — {data}', 'NOME · DATA': f'{nome} · {data}'}
    if any(original.count(k) != 1 for k in titulos):
        raise ValueError('Cabeçalho do modelo inválido')
    html = re.sub(r'NOME — DATA|NOME · DATA', lambda m: titulos[m[0]], original)
    return ALVOS.sub(inserir, html)
