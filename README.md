# Trilha de treinamento do corretor · Grupo Capital DF

Site publicado pelo GitHub Pages: https://grupocapitalfilialbrasilia-oss.github.io/treinamento-grupo-capital/

- `index.html` e `aulas/` são gerados por um script a partir do conteúdo das aulas (não editar à mão sem atualizar o conteúdo de origem).
- `assets/aula.js` toca o áudio da Sarah (audio/sarah/<id>.mp3), marca na tela o trecho lido e guarda o progresso no navegador.
- `ferramentas/narracao.py` grava os áudios da Sarah (voz brasileira, ver `ferramentas/voz_sarah.py`) com respiração, pausas e a trilha sonora original de `ferramentas/trilha_sonora.py`. Depois de mudar uma aula: `python3 ferramentas/gerar_trilha.py .` e `python3 ferramentas/narracao.py .` (só regrava o que mudou).
- `originais/` guarda os materiais de origem em PDF.
- `manual-das-administradoras.html`, `aula-carta-contemplada.html` e `simulador-alavancagem.html` são materiais completos ligados às aulas 3, 7 e 8.
- `simulador-apresentacao.html` é o simulador para usar com o cliente; abre pela página inicial e pela aula 8.
- `ferramentas/`: conteúdo das aulas (aulas_1.py, aulas_2.py e aulas_kuota.py, com as aulas 14 e 15) e o gerador. Para mudar uma aula, edite o conteúdo e rode `python3 ferramentas/gerar_trilha.py .`
