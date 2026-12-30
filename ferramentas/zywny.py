#!/usr/bin/env python3
"""Monta o curso "Piano Jazz do Zero" no formato do app Zywny.

Lê build/site/lista.json (gerado por web.py) e as descrições de
ferramentas/zywny/NN.md, copia só as partituras citadas e escreve a pasta do
curso em build/zywny/piano-jazz-do-zero/.
"""

import argparse
import json
import re
import shutil
import sys
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
CURSO = 'piano-jazz-do-zero'

# Estudos só de ritmo: a altura não vale nada neles.
SO_RITMO = {'c6d', 'c19a', 'c19b', 'c26d', 'c26g', 'c26j'}

# Tipos e chaves que o app ainda não tem.
TIPOS_PENDENTES = {
    'improvise', 'performance', 'comp-listen', 'contrast',
    'transpose-by-degree', 'transcribe', 'chart-hunt',
}
CHAVES_PENDENTES = {'shift', 'top-voice'}

# Padrões nomeados do play-chart que já vêm em swing.
PADROES_COM_SWING = ('charleston', 'jazz-in-2', 'boogie')

CITACAO = re.compile(r'\{score:\s*([^}\s]+)\s*\}')
BLOCO = re.compile(r'^```zywny-([a-z-]+)\n(.*?)^```$', re.M | re.S)


class Erro(Exception):
    pass


def ler_lista(caminho):
    if not caminho.is_file():
        raise Erro(f'falta {caminho}: rode "python3 ferramentas/web.py" antes')
    return {item['id']: item for item in json.loads(caminho.read_text('utf-8'))}


def achar_partitura(musicxml, ident):
    fim = '-' + ident.replace('_', '-') + '.musicxml'
    achados = sorted(p for p in musicxml.glob('*/*.musicxml') if p.name.endswith(fim))
    if len(achados) != 1:
        nomes = ', '.join(p.name for p in achados) or 'nenhum'
        raise Erro(f'partitura {ident}: esperava um arquivo "*{fim}", achei {nomes}')
    return achados[0]


def campos(corpo):
    """As chaves de primeiro nível de um bloco, com o valor como texto."""
    achados = {}
    for linha in corpo.splitlines():
        m = re.match(r'^([a-z][a-z-]*):\s*(.*)$', linha)
        if m:
            achados[m.group(1)] = m.group(2).strip()
    return achados


def conferir_bloco(tipo, bloco, lista, onde):
    ident = bloco.get('id', '?')
    onde = f'{onde}: {ident}'
    pendentes = CHAVES_PENDENTES & set(bloco)
    if bloco.get('type') in TIPOS_PENDENTES:
        pendentes.add(bloco['type'])
    if pendentes:
        raise Erro(f'{onde}: chave pendente, o app ainda não tem: {", ".join(sorted(pendentes))}')
    if tipo != 'exercise':
        return
    citadas = CITACAO.findall(bloco.get('file', ''))
    for nome in citadas:
        if lista[nome].get('compasso') is None or nome in SO_RITMO:
            raise Erro(f'{onde}: {nome} não tem compasso ou é só de ritmo; '
                       'não serve a exercício que cobra altura ou tempo')
    precisa_swing = 'swing' in bloco or bloco.get('pattern') in PADROES_COM_SWING or (
        bloco.get('type') == 'play-score'
        and bloco.get('mode') == 'realtime'
        and any(lista[nome].get('sw') for nome in citadas))
    if precisa_swing and not re.search(r'\bswing:\s*auto\b', bloco.get('pass', '')):
        raise Erro(f'{onde}: exercício com swing sem "swing: auto" no pass')


def montar(saida, descricoes, caminho_lista, musicxml):
    lista = ler_lista(caminho_lista)
    capitulos = sorted(descricoes.glob('[0-9][0-9].md'))
    if not capitulos:
        raise Erro(f'nenhuma descrição de capítulo em {descricoes}')

    # Partituras escritas para o curso (o que o método não tem pronto), em 4/4.
    proprias = {p.stem: p for p in (descricoes / 'partituras').glob('*.musicxml')}
    for nome in proprias:
        if nome in lista:
            raise Erro(f'partituras/{nome}: esse id já é do método')
        lista[nome] = {'id': nome, 'compasso': '4/4'}

    ids_vistos = {}
    partituras = {}
    licoes = {}
    for capitulo in capitulos:
        texto = capitulo.read_text('utf-8')
        for nome in CITACAO.findall(texto):
            if nome not in lista:
                raise Erro(f'{capitulo.name}: partitura desconhecida: {nome}')
            partituras.setdefault(nome, None)
        for tipo, corpo in BLOCO.findall(texto):
            bloco = campos(corpo)
            if 'id' in bloco:
                if bloco['id'] in ids_vistos:
                    raise Erro(f'{capitulo.name}: id repetido: {bloco["id"]} '
                               f'(já em {ids_vistos[bloco["id"]]})')
                ids_vistos[bloco['id']] = capitulo.name
            conferir_bloco(tipo, bloco, lista, capitulo.name)
        texto = CITACAO.sub(lambda m: f'media/{m.group(1)}.musicxml', texto)
        if '{score' in texto:
            raise Erro(f'{capitulo.name}: citação "{{score" mal escrita')
        licao = re.search(r'^id:\s*(\S+)$', texto, re.M)
        if not licao:
            raise Erro(f'{capitulo.name}: falta o "id" da lição')
        if licao.group(1) in licoes:
            raise Erro(f'{capitulo.name}: id repetido: {licao.group(1)}')
        licoes[licao.group(1)] = (capitulo.name, texto)

    for nome in partituras:
        partituras[nome] = proprias.get(nome) or achar_partitura(musicxml, nome)

    curso = (descricoes / 'course.md').read_text('utf-8')
    indice = 'lessons:\n' + ''.join(
        f'  - {ident}\n' for ident in licoes)
    cabecalho = curso.split('\n---\n', 1)
    if len(cabecalho) != 2:
        raise Erro('course.md: falta o cabeçalho entre "---"')
    curso = f'{cabecalho[0]}\n{indice}---\n{cabecalho[1]}'

    pasta = saida / CURSO
    shutil.rmtree(pasta, ignore_errors=True)
    (pasta / 'lessons').mkdir(parents=True)
    (pasta / 'media').mkdir()
    (pasta / 'course.md').write_text(curso, 'utf-8')
    for arquivo, texto in licoes.values():
        (pasta / 'lessons' / arquivo).write_text(texto, 'utf-8')
    for nome, origem in sorted(partituras.items()):
        shutil.copyfile(origem, pasta / 'media' / f'{nome}.musicxml')
    shutil.copyfile(descricoes / 'pendentes.txt', saida / 'pendentes.txt')
    return pasta, len(licoes), len(ids_vistos), len(partituras)


def main(argumentos=None):
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--saida', type=Path, default=RAIZ / 'build' / 'zywny')
    ap.add_argument('--descricoes', type=Path, default=RAIZ / 'ferramentas' / 'zywny')
    ap.add_argument('--lista', type=Path, default=RAIZ / 'build' / 'site' / 'lista.json')
    ap.add_argument('--musicxml', type=Path, default=RAIZ / 'texto' / 'musicxml')
    args = ap.parse_args(argumentos)
    try:
        pasta, licoes, blocos, partituras = montar(
            args.saida, args.descricoes, args.lista, args.musicxml)
    except Erro as e:
        print(f'erro: {e}', file=sys.stderr)
        return 1
    print(f'{pasta}: {licoes} lições, {blocos} blocos com id, {partituras} partituras')
    return 0


if __name__ == '__main__':
    sys.exit(main())
