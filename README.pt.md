[繁體中文](README.md) · [简体中文](README.zh-CN.md) · [English](README.en.md) · [日本語](README.ja.md) · [Deutsch](README.de.md) · **Português** · [हिन्दी](README.hi.md)

# Baixador de Vídeos (Easy Video Downloader)

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE) [![test](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml/badge.svg)](https://github.com/UncleMY/easy-video-downloader/actions/workflows/test.yml) ![Windows | macOS | Linux](https://img.shields.io/badge/platform-Windows%20%7C%20macOS%20%7C%20Linux-blue)

Cole o link de um vídeo no seu computador para baixar vídeos públicos, ou apenas o áudio, do Douyin, TikTok, YouTube, Bilibili, Facebook e X. O programa roda somente no seu computador. Para vídeos públicos comuns, não é preciso fazer login em nada.

A interface está disponível em 繁體中文, 简体中文, English, 日本語, Deutsch, Português e हिन्दी. Ela abre em chinês tradicional por padrão; troque o idioma no menu do canto superior direito da página.

### [⬇️ Baixar o Baixador de Vídeos (ZIP)](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip)

Você também pode ver todas as versões na [página de Releases](https://github.com/UncleMY/easy-video-downloader/releases/latest).

![Tela principal do Baixador de Vídeos](docs/screenshot-main-pt.png)

## Início rápido

### Windows

1. Instale o [Python](https://www.python.org/downloads/windows/) 3.10 ou mais recente. Durante a instalação, marque **Add python.exe to PATH**. (Pule esta etapa se já tiver o Python.)
2. [Baixe o ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) e descompacte.
3. Clique duas vezes em `start.bat`. O navegador abre http://localhost:8000 .

### macOS

1. Instale o Python 3.10 ou mais recente pelo [site oficial do Python](https://www.python.org/downloads/macos/). (O Python que vem com o macOS geralmente é a versão 3.9, antiga demais.)
2. [Baixe o ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) e descompacte.
3. Clique duas vezes em `啟動影片下載器.command`. O navegador abre http://localhost:8000 . Se o macOS bloquear na primeira vez, veja [Primeira abertura no macOS](#primeira-abertura-no-macos).

### Linux

1. Instale o Python e o pacote de ambientes virtuais, por exemplo no Debian / Ubuntu: `sudo apt install python3 python3-venv python3-pip`
2. [Baixe o ZIP](https://github.com/UncleMY/easy-video-downloader/releases/latest/download/easy-video-downloader.zip) e descompacte.
3. Nessa pasta, execute `./start.sh`. O navegador abre http://localhost:8000 .

Na primeira execução, os demais componentes são instalados automaticamente, o que pode levar alguns minutos. Mantenha a janela do Terminal ou de comando aberta enquanto usa o programa. Se o Python 3.10 ou mais recente não estiver instalado, o arquivo de inicialização mostra um aviso com o link para baixar o Python e para, sem alterar nada.

## ⚠️ Recurso opcional: posts do X marcados como conteúdo sensível

> [!CAUTION]
> **Baixar conteúdo sensível com o seu próprio login do X pode fazer com que essa conta do X seja restringida ou suspensa.** Se não quiser correr esse risco, não clique em “Baixar mesmo assim”.
>
> Vídeos públicos comuns do X não exigem login. Se o X marcou um post como conteúdo sensível, a página mostra um aviso e o botão **Baixar mesmo assim (usar o login do X no navegador)**.
>
> Se você clicar nesse botão, o programa lê temporariamente, somente no seu computador, o **cookie** que o navegador escolhido usa para manter o login no X. Um cookie é um pequeno dado de login que o navegador guarda no seu computador para que o site saiba que você está conectado. O programa não salva esses dados em outro arquivo nem os envia para lugar nenhum.
>
> No macOS, para ler os dados de login do Safari ou do Chrome, o Terminal precisa de **Acesso Total ao Disco** (o arquivo de inicialização roda no Terminal). Abra **Ajustes do Sistema → Privacidade e Segurança → Acesso Total ao Disco** e ative o Terminal. Chrome, Edge ou Brave podem pedir permissão para acessar as Chaves (Keychain); clique em **Permitir**. Depois de terminar, você pode desativar novamente o Acesso Total ao Disco do Terminal.

## Recursos

- Vídeos públicos do [Douyin](https://www.douyin.com/), [TikTok](https://www.tiktok.com/), [YouTube](https://www.youtube.com/), [Bilibili](https://www.bilibili.com/), [Facebook](https://www.facebook.com/) e [X](https://x.com/) (antigo Twitter).
- Os vídeos do Douyin são salvos na versão original, sem marca d’água.
- Posts de fotos do Douyin também podem ser salvos (em uma pasta, com cada imagem em um arquivo).
- Escolha a melhor qualidade ou **H.264 compatível com QuickTime** (mais fácil de reproduzir no QuickTime do Mac; é a opção padrão). A resolução máxima pode ser limitada em “⚙ Configurações” (de 4K até 480p).
- Baixe somente o áudio, em MP3.
- Cole vários links de uma vez, um por linha.
- A interface tem 7 idiomas e lembra a sua escolha.
- Caracteres do chinês simplificado nos títulos dos vídeos são convertidos para chinês tradicional, e o título é usado como nome do arquivo.

Conteúdos que exigem login para assistir (por exemplo, vídeos privados ou posts só para amigos) não podem ser baixados.

## Novidades da versão 1.1 e as configurações

Estes recursos estão disponíveis a partir da versão 1.1.0. A tela principal continua simples: cole o link, escolha o formato e clique em **Iniciar download**. As opções que você raramente usa ficam em **⚙ Configurações**, ao lado do menu de formato, e são lembradas.

- **Parar, pausar e continuar:** qualquer download pode ser pausado e continuado depois do ponto onde parou; ao parar, os arquivos temporários incompletos são apagados.
- **Excluir um item por vez:** o menu “⋯” de cada item concluído oferece “Remover só da lista” ou “Excluir arquivo…” (pede confirmação, e o arquivo vai para a Lixeira, de onde ainda pode ser restaurado).
- **Tentar de novo:** itens que falharam ou foram interrompidos têm o botão **Tentar de novo**, sem precisar colar o link outra vez.
- **Bilibili:** vídeos únicos e vídeos com várias partes.
- **Escolha de episódios:** vídeos do Bilibili com várias partes e playlists do YouTube abrem uma lista em que você marca os episódios desejados, ou seleciona todos ou nenhum.
- **Progresso:** porcentagem, velocidade, tempo restante e tamanho do arquivo; se o espaço livre no disco puder não bastar, você é avisado antes de o download começar.
- **Aviso de duplicado:** se você já baixou o mesmo vídeo, o programa pergunta se quer pular ou baixar de novo.
- **Legendas (opcional):** quando o YouTube ou o Bilibili oferecem legendas, elas são salvas como arquivos `.srt`.
- **⚙ Configurações:** resolução máxima (sem limite, 4K, 1440p, 1080p, 720p, 480p), pasta de destino, legendas e login do Bilibili.
- **Atualização automática do componente de download:** depois que o programa inicia, o yt-dlp (o componente que faz os downloads) se atualiza em segundo plano. Se isso falhar, os downloads continuam funcionando.

![Janela de configurações](docs/screenshot-settings-pt.png)

### Bilibili e login

Sem login, o Bilibili costuma oferecer no máximo 480p a 720p. Para 1080p ou mais, ative “Usar o login do Bilibili do navegador” em **⚙ Configurações**.

> [!CAUTION]
> **Se você ativar o login do Bilibili, sua conta do Bilibili pode ser restringida.** Se não quiser correr esse risco, deixe a opção desativada.
>
> Quando ela está ativada, a cada download de um vídeo do Bilibili o programa lê, somente no seu computador, os **cookies** (dados de login que o navegador guarda no seu computador) do Bilibili no navegador escolhido. O programa não os salva, não os envia para lugar nenhum e nunca os grava nos arquivos do projeto. Os pedidos de permissão do macOS e dos navegadores são os mesmos descritos acima para o X.

Veja em [CHANGELOG.md](CHANGELOG.md) o que mudou em cada versão. Suas configurações e o histórico de downloads ficam na pasta `.easy-video-downloader`, dentro da sua pasta de usuário, e não se perdem ao atualizar o programa.

## Requisitos e status dos testes

- Python 3.10 ou mais recente.
- Cada atualização é testada automaticamente no GitHub Actions: o programa é iniciado e baixa de fato um vídeo do Douyin, e o arquivo de inicialização é verificado em um computador sem Python para garantir que mostra o aviso correto.
  - **Windows:** aprovado nos testes automáticos (windows-latest, incluindo iniciar pelo `start.bat` e baixar um vídeo).
  - **macOS:** aprovado nos testes automáticos (macos-latest) e em uso em um Mac com Apple Silicon.
  - **Linux:** aprovado nos testes automáticos (ubuntu-latest).
- Os testes automáticos também cobrem as configurações, parar e excluir arquivos, e baixam um vídeo do Bilibili. Nas máquinas de teste do GitHub, o Bilibili recusa conexões comuns do yt-dlp; por isso só a rota alternativa (a interface web pública do Bilibili) foi verificada. A rota comum do yt-dlp e o login do Bilibili (1080p ou mais) não foram testados automaticamente.

## Mais detalhes

### Primeira abertura no macOS

Se o macOS disser que o arquivo não pode ser aberto porque o desenvolvedor não pode ser verificado:

1. Clique em `啟動影片下載器.command` com a tecla Control pressionada, escolha **Abrir** e clique em **Abrir** novamente no aviso.
2. Se não houver a opção **Abrir** (macOS 15 ou mais recente), vá a **Ajustes do Sistema → Privacidade e Segurança**, encontre o aviso sobre o arquivo mais abaixo, clique em **Abrir Mesmo Assim** e clique duas vezes no arquivo de novo.

É uma verificação de segurança do macOS, normalmente necessária só na primeira vez.

### Windows

Se aparecer um aviso de segurança, escolha **Executar** ou **Executar assim mesmo**. Mantenha a janela preta de comando aberta.

### Linux

Você também pode clicar duas vezes em `start.sh` no gerenciador de arquivos e escolher **Executar no terminal**. Se aparecer um erro de permissão, execute antes `chmod +x start.sh`.

## Como usar

1. No Douyin, TikTok, YouTube, Bilibili, Facebook ou X, abra o vídeo, toque em **Compartilhar** e depois em **Copiar link**.
2. Cole o link na caixa do Baixador de Vídeos. Você pode colar vários links, um por linha.
3. Escolha o formato (H.264 para QuickTime, melhor qualidade ou somente áudio em MP3) e clique em **Iniciar download**. Para limitar a resolução, abra antes **⚙ Configurações**.
4. Ao terminar, clique em **Reproduzir** ou em **Mostrar no Finder** (macOS) / **Mostrar na pasta** (Windows e Linux).
5. Para mudar o idioma da interface, use o menu de idiomas no canto superior direito da página.
6. Para sair, feche a janela do Terminal ou de comando, ou pressione Control+C nela. Da próxima vez, basta clicar duas vezes no arquivo de inicialização.

Os arquivos são salvos na pasta `影片下載` dentro da sua pasta Downloads (por exemplo, `Downloads/影片下載`). O nome da pasta não muda, seja qual for o idioma da interface.

![Um download concluído na lista](docs/screenshot-done-pt.png)

## Perguntas frequentes

**Os vídeos do Douyin vêm com marca d’água?**  
Não. A ferramenta baixa a versão original do Douyin, sem marca d’água.

**Posso baixar vídeos do Facebook ou do X?**  
Sim, se forem públicos. Vídeos que exigem login (privados ou só para amigos) não podem ser baixados. Para posts do X marcados como sensíveis, veja “Recurso opcional” acima.

**Por que alguns downloads falham?**  
Vídeos privados, excluídos ou que exigem login ou verificação de idade não podem ser baixados. Se a rede estiver instável ou a plataforma estiver limitando acessos temporariamente, tente novamente mais tarde.

**A ferramenta usa a minha conta?**  
Normalmente, não. A ferramenta roda apenas no seu computador e acessa vídeos públicos como visitante. Os dados de login do X no navegador só são lidos se um post estiver marcado como sensível e você clicar em **Baixar mesmo assim**, como descrito acima.

**O arquivo de inicialização diz que o Python não foi encontrado. O que fazer?**  
Instale o Python 3.10 ou mais recente conforme a etapa 1 do “Início rápido” e clique duas vezes no arquivo de inicialização de novo. No Windows, marque **Add python.exe to PATH** durante a instalação.

**Para que posso usar os arquivos?**  
Somente para assistir e estudar de forma pessoal. Peça autorização ao criador original e siga os termos de cada plataforma antes de republicar, reenviar ou usar comercialmente.

## Aviso legal e licença

Esta ferramenta é somente para estudo pessoal. Respeite os direitos autorais dos criadores originais e os termos de uso de cada plataforma de vídeo. Este projeto não tem nenhum vínculo com Douyin, TikTok, YouTube, Bilibili, Facebook ou X. O software é fornecido “no estado em que se encontra”, sem garantia de qualquer tipo; você é o único responsável por quaisquer perdas, restrições de conta ou responsabilidades legais decorrentes do uso.

O texto completo está em [DISCLAIMER.md](DISCLAIMER.md) (em chinês e inglês). Este projeto é distribuído sob a [MIT License](LICENSE).
