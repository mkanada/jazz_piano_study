#!/usr/bin/env python3
"""Testes do gerador do curso: python3 ferramentas/test_zywny.py"""

import contextlib
import io
import json
import re
import tempfile
import unittest
from pathlib import Path

import zywny

DESCRICOES = zywny.RAIZ / 'ferramentas' / 'zywny'

LICAO = """---
id: cap-01
title: Um
---

{blocos}
"""


def exercicio(ident, resto):
    return f'```zywny-exercise\nid: {ident}\ntitle: T\n{resto}\n```\n'


class Gerador(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.pasta = Path(temp.name)
        (self.pasta / 'desc').mkdir()
        (self.pasta / 'xml' / '01').mkdir(parents=True)
        for nome in ('c1a', 'c6d', 'c9z', 's-x-C'):
            (self.pasta / 'xml' / '01' / f'01.01-{nome}.musicxml').write_text('<x/>')
        itens = [
            {'id': 'c1a', 'compasso': '4/4'},
            {'id': 'c6d', 'compasso': '4/4'},
            {'id': 'c9z', 'compasso': None},
            {'id': 's_x_C', 'compasso': '4/4', 'sw': 1},
        ]
        (self.pasta / 'lista.json').write_text(json.dumps(itens))
        (self.pasta / 'desc' / 'course.md').write_text('---\nformat: 1\n---\n\nTexto.\n')
        (self.pasta / 'desc' / 'pendentes.txt').write_text('')

    def gerar(self, *blocos, saida='saida'):
        (self.pasta / 'desc' / '01.md').write_text(LICAO.format(blocos='\n'.join(blocos)))
        erros = io.StringIO()
        with contextlib.redirect_stderr(erros), contextlib.redirect_stdout(io.StringIO()):
            codigo = zywny.main([
                '--saida', str(self.pasta / saida),
                '--descricoes', str(self.pasta / 'desc'),
                '--lista', str(self.pasta / 'lista.json'),
                '--musicxml', str(self.pasta / 'xml'),
            ])
        return codigo, erros.getvalue()

    def recusa(self, trecho, *blocos):
        codigo, erros = self.gerar(*blocos)
        self.assertEqual(codigo, 1)
        self.assertIn(trecho, erros)

    def test_gera_e_copia_so_o_citado(self):
        codigo, erros = self.gerar(exercicio('a', 'type: play-score\nfile: {score: c1a}'))
        self.assertEqual(codigo, 0, erros)
        curso = self.pasta / 'saida' / zywny.CURSO
        self.assertEqual([p.name for p in (curso / 'media').iterdir()], ['c1a.musicxml'])
        self.assertIn('file: media/c1a.musicxml', (curso / 'lessons' / '01.md').read_text())
        self.assertIn('  - cap-01\n', (curso / 'course.md').read_text())

    def test_partitura_propria_do_curso(self):
        (self.pasta / 'desc' / 'partituras').mkdir()
        (self.pasta / 'desc' / 'partituras' / 'minha.musicxml').write_text('<y/>')
        codigo, erros = self.gerar(exercicio('a', 'type: play-score\nfile: {score: minha}'))
        self.assertEqual(codigo, 0, erros)
        copia = self.pasta / 'saida' / zywny.CURSO / 'media' / 'minha.musicxml'
        self.assertEqual(copia.read_text(), '<y/>')

    def test_id_desconhecido(self):
        self.recusa('partitura desconhecida: nada',
                    exercicio('a', 'type: play-score\nfile: {score: nada}'))

    def test_sem_compasso_ou_so_ritmo(self):
        for nome in ('c9z', 'c6d'):
            self.recusa('não tem compasso ou é só de ritmo',
                        exercicio('a', f'type: play-score\nfile: {{score: {nome}}}'))
        codigo, erros = self.gerar('```zywny-score\nfile: {score: c9z}\n```\n')
        self.assertEqual(codigo, 0, erros)

    def test_id_de_exercicio_repetido(self):
        bloco = exercicio('a', 'type: find-key')
        self.recusa('id repetido: a', bloco, bloco)

    def test_chave_pendente(self):
        self.recusa('chave pendente', exercicio('a', 'type: improvise'))
        self.recusa('chave pendente', exercicio('a', 'type: play-chart\nshift: 1'))

    def test_swing_tem_de_ser_cobrado(self):
        toca = 'type: play-score\nfile: {score: s_x_C}\nmode: realtime\n'
        self.recusa('sem "swing: auto"', exercicio('a', toca + 'pass: {accuracy: 90}'))
        self.recusa('sem "swing: auto"',
                    exercicio('a', 'type: play-chart\npattern: charleston\npass: {accuracy: 90}'))
        codigo, erros = self.gerar(exercicio('a', toca + 'pass: {accuracy: 90, swing: auto}'))
        self.assertEqual(codigo, 0, erros)

    def test_duas_geracoes_iguais(self):
        def foto():
            raiz = self.pasta / 'saida'
            return {str(p.relative_to(raiz)): p.read_bytes()
                    for p in raiz.rglob('*') if p.is_file()}

        bloco = exercicio('a', 'type: play-score\nfile: {score: c1a}')
        self.gerar(bloco)
        primeira = foto()
        (self.pasta / 'saida' / zywny.CURSO / 'media' / 'sobra.musicxml').write_text('x')
        self.gerar(bloco)
        self.assertEqual(primeira, foto())


class Cobertura(unittest.TestCase):
    """A seção 6 do documento: todo critério "App" dos caps. 1 a 13."""

    def test_todo_criterio_tem_exercicio_ou_pendencia(self):
        documento = (zywny.RAIZ / 'docs' / 'exercicios-zywny.md').read_text('utf-8')
        secao = documento.split('\n## 6', 1)[1].split('\n## 7', 1)[0]
        do_app = {
            numero for numero, como in re.findall(
                r'^\|\s*(\d+\.\d+)\s*\|.*\|\s*(App|Parte|Aluno)\s*\|[^|]*\|?\s*$', secao, re.M)
            if como == 'App' and int(numero.split('.')[0]) <= 13
        }
        if not do_app:
            do_app = {
                m.group(1) for m in re.finditer(r'^\|\s*(\d+\.\d+)\s*\|(.*)$', secao, re.M)
                if re.search(r'\|\s*App\b', m.group(2)) and int(m.group(1).split('.')[0]) <= 13
            }
        cobertos = set()
        for capitulo in DESCRICOES.glob('[0-9][0-9].md'):
            for tipo, corpo in zywny.BLOCO.findall(capitulo.read_text('utf-8')):
                if tipo == 'exercise' and 'criterion' in zywny.campos(corpo):
                    cobertos.add(zywny.campos(corpo)['criterion'].strip('"'))
        pendentes = set(re.findall(
            r'^(\d+\.\d+) \|', (DESCRICOES / 'pendentes.txt').read_text('utf-8'), re.M))
        self.assertEqual(len(do_app), 30, sorted(do_app))
        self.assertEqual(do_app - cobertos - pendentes, set())
        self.assertEqual(cobertos & pendentes, set())
        print(f'\ncritérios "App": {len(do_app)}; com exercício {len(do_app & cobertos)}; '
              f'pendentes {len(do_app & pendentes)}')


if __name__ == '__main__':
    unittest.main()
