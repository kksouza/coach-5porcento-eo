# Coach 5% · Shelters

**Versão 0.3.0 · Piloto**

Para preparar o Fórum, diga **“Bora preencher minha ficha dos 5%”**. Se quiser só falar, diga **“Modo desabafo”**. Você decide o que entra na ficha e o que vai compartilhar.

Projeto independente de membros. A ficha adapta as worksheets de Forum Training da Entrepreneurs’ Organization. A EO não publica nem endossa esta versão.

## Como usar

Escolha uma conversa privada por encontro. Fale do que mais mexeu com você desde o último Fórum, em qualquer ordem. O coach acompanha Trabalho, Família e Pessoal. Ele pergunta o que aconteceu, como você se sentiu e o que aprendeu sobre si. Se entender errado, corrija com suas palavras.

| Diga | O que acontece |
| --- | --- |
| Tenho 15 minutos | O coach reduz perguntas secundárias e prioriza as três áreas. |
| Modo desabafo | A preparação pausa. Você pode começar assim mesmo sem ficha. |
| Pronto | Ao terminar o desabafo, você recebe os trechos organizados e escolhe entre aprofundar ou encerrar. |
| Só quero parar | A conversa termina sem resumo. |
| O que falta? ou Modo questionário | Você recebe uma lista numerada de lacunas e pode responder por número. |
| Volta para a significância | O coach retoma o que você aprendeu sobre si. |
| Regras | O coach retoma a postura combinada sem perder as respostas. |
| Fecha a ficha ou Preciso entrar no Fórum | Você recebe o HTML com o que já confirmou. Os campos restantes ficam em branco. |

**Voz.** Fale à vontade. Para ditar, use o microfone do campo de texto em blocos curtos. A conversa por voz contínua também é uma opção. O comportamento diante de pausas e o acesso a arquivos variam por plataforma. Se a voz interromper ou não entregar o documento, volte ao texto na mesma conversa e diga “Fecha a ficha”. Confira se o contexto foi preservado.

**Entrega.** Abra o HTML no navegador e use Imprimir para salvar em PDF ou imprimir em A4. A quantidade de páginas depende das respostas. Se receber código, salve o conteúdo do bloco em UTF-8 com extensão .html. Confira a ficha antes de compartilhar.

## Instalação individual

- **Plugin instalado** — selecione Coach 5% · Shelters na sua conta e inicie uma nova conversa.
- **Projeto ou chat** — use o conteúdo de `instrucoes-coach-5porcento.md` como instruções e anexe `ficha-5porcento-template.html`. Dentro do pacote, a cópia das instruções tem extensão `.txt`. Se o assistente não aceitar projetos, anexe o modelo e cole as instruções no início da conversa.
- **Pacote** — na raiz do repositório, com Python 3.10 ou superior, rode `python3 scripts/pacote.py`. Importe o ZIP gerado em um ambiente compatível. O ZIP automático de código-fonte do GitHub requer essa etapa. O pacote inclui os manifestos, instruções, manual, ficha em branco e o gerador local opcional.

## Privacidade

Use sua própria conta e confira as configurações de histórico, retenção e treinamento. A ficha é pessoal. O pacote não contém conexão de envio nem centraliza relatos. O serviço onde você conversa aplica suas próprias regras de armazenamento. O coach não substitui atendimento profissional.

O feedback após a ficha é opcional. Uma proposta técnica deve deixar de fora nomes, falas, episódios, fichas e outros elementos identificáveis. Revise o texto e o destino antes de confirmar. O envio nesta versão é manual. O fluxo Google Forms → Apps Script → GitHub Issues depende de validação separada. Não publique material de sessão em issues, inclusive em repositórios privados.

## Manutenção no repositório

A fonte das regras é `instrucoes-coach-5porcento.md`. O empacotador gera SKILL.md e a cópia em texto a partir dela. O manifesto público omite os dados pessoais de autoria. Ao atualizar uma instalação privada, preserve os metadados de autoria e os comandos iniciais dessa instalação.

Rode `python3 -B -m unittest discover -s tests -v` e siga `tests/conversas.md` para conferir o comportamento. Consulte `PRIVACIDADE.md` antes de contribuir. Use somente dados inventados em testes. O código de preenchimento recebe um dicionário em memória, sem rede, e devolve o HTML. As chaves aceitas estão em `scripts/ficha.py`.
