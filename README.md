# Trilha de treinamento do corretor · Grupo Capital DF

Site publicado pelo GitHub Pages: https://grupocapitalfilialbrasilia-oss.github.io/treinamento-grupo-capital/

- `index.html` e `aulas/` são gerados por um script a partir do conteúdo das aulas (não editar à mão sem atualizar o conteúdo de origem).
- `assets/aula.js` toca o áudio da Sarah (audio/sarah/<id>.mp3), marca na tela o trecho lido e guarda o progresso no navegador.
- `ferramentas/narracao.py` grava os áudios da Sarah (voz brasileira, ver `ferramentas/voz_sarah.py`) com respiração, pausas e a trilha sonora original de `ferramentas/trilha_sonora.py`. Depois de mudar uma aula: `python3 ferramentas/gerar_trilha.py .` e `python3 ferramentas/narracao.py .` (só regrava o que mudou).
- `originais/` guarda os materiais de origem em PDF.
- `manual-das-administradoras.html`, `aula-carta-contemplada.html` e `simulador-alavancagem.html` são materiais completos ligados às aulas 3, 7 e 8.
- `simulador-apresentacao.html` é o simulador para usar com o cliente; abre pela página inicial e pela aula 8.
- `ferramentas/`: conteúdo das aulas (aulas_1.py, aulas_2.py e aulas_kuota.py, com as aulas 14 e 15) e o gerador. Para mudar uma aula, edite o conteúdo e rode `python3 ferramentas/gerar_trilha.py .`
- `ferramentas/complementos.py`: os 6 complementos (itens com + na página inicial), que entram logo depois da aula indicada em `apos` sem mudar a numeração das 17 aulas.
- `ferramentas/videos.py`: vídeos do canal no YouTube (os mesmos da Universidade do Consórcio) que aparecem no rodapé de cada página, fora da narração. A lista do que ficou de fora, e por quê, está no fim do arquivo.

## Treinamento Método QR (à parte)

Treinamento separado da trilha, com endereço próprio: https://grupocapitalfilialbrasilia-oss.github.io/treinamento-grupo-capital/metodo-qr/

- Conteúdo em `ferramentas/aulas_metodo_qr.py` (9 aulas, a partir do estudo da Universidade QR). Páginas em `metodo-qr/`, áudios da Sarah em `metodo-qr/audio/`.
- Depois de mudar uma aula: `python3 ferramentas/gerar_metodo_qr.py .` e `python3 ferramentas/narracao.py . --qr` (só regrava o que mudou).
- O progresso fica no mesmo navegador, com ids próprios (`qr-...`), sem misturar com a trilha.

## Gestor do ecossistema (capacitação dos gestores, à parte)

Capacitação imobiliária para os gestores, 25 dias úteis de 10 minutos: https://grupocapitalfilialbrasilia-oss.github.io/treinamento-grupo-capital/gestores/

- Conteúdo em `ferramentas/aulas_gestores.py`. Páginas em `gestores/aulas/`, áudios da Sarah em `gestores/audio/`.
- Depois de mudar uma aula: `python3 ferramentas/gerar_gestores.py .` e `python3 ferramentas/narracao.py . --gestores` (só regrava o que mudou).
- `gestores/ferramentas.html` (diagnóstico, potencial da base, meta de trás para frente, quadro do funil, pautas, plano e anotações), `gestor.js` e `gestor.css` são editados à mão.
- Progresso, anotações e plano ficam só no navegador de cada gestor.
