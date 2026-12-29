# Piano Jazz do Zero

Método de piano jazz em português, do primeiro dó ao solo completo: 30 capítulos, apêndices e 1.015 partituras, todas com áudio.

**[Baixar o livro em PDF](Piano_Jazz_do_Zero.pdf)**

## O que há aqui

| Pasta | Conteúdo |
|---|---|
| `capitulos/` | Texto e partituras do livro, em Typst com uma notação compacta própria |
| `audio/` | MP3 e MIDI de cada partitura, por capítulo |
| `texto/` | As partituras em ABC e MusicXML |
| `ferramentas/` | Programas em Python que geram o livro, os áudios e a página web |
| `web/` | Modelo da página web |

## Gerar de novo

```bash
python3 ferramentas/montar.py         # PDF
python3 ferramentas/audio.py          # MIDI e MP3
python3 ferramentas/texto.py          # ABC e MusicXML
python3 ferramentas/web.py            # página em build/site (depois dos dois primeiros)
python3 ferramentas/colisoes.py       # acusa as duas mãos na mesma tecla
python3 ferramentas/confere_audio.py  # compara os áudios com as partituras
```

É preciso ter Python 3 com NumPy, [Typst](https://typst.app), [Verovio](https://www.verovio.org), FluidSynth e FFmpeg. Os caminhos do Verovio e dos soundfonts estão no começo de `ferramentas/partitura.py` e `ferramentas/audio.py`; ajuste-os à sua máquina. Os soundfonts não acompanham o projeto.

`capitulos/43-apD.typ` (leituras à primeira vista) é gerado por `ferramentas/leituras.py`: mude a regra, não o arquivo.

## Licença

[MIT](LICENSE).
