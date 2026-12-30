# NBT AACP — edição experimental F31 PT-PT
**Código-fonte para desenvolvimento — não é um instalador nem um firmware. Não copiar para a pen USB do carro.**

Base: valinet/nbt-aacp, tag v2026.12.25.154-0d6c4616, commit 0d6c461679ddca6cda108250052e19281848de7a.
Destino pretendido: BMW F31 320d, 2013, caixa manual, NBT_L15184A (iDrive 4).
A instalação original funcional não foi modificada. A licença e os créditos de origem permanecem no projeto.

## Alterado nesta edição
- Tradução PT-PT dos recursos nativos da língua pt, incluindo estado da ligação, títulos, mensagens de reinício e do registo.
- Menus, opções e descrições estáticas em português nesta cópia personalizada (também onde o original tinha textos fixos em inglês). Algumas linhas dinâmicas, nomes de dispositivos, mensagens técnicas e interfaces de terceiros continuam em inglês.
- Tradução PT-PT dos sete ficheiros de idioma existentes como referência no servidor web; o idioma pode ser escolhido no servidor, se já estiver instalado/configurado.
- Validação de índices de seleção, ganho em tempo real e identificador de slot antes de qualquer escrita em settings.hpp.
- Consulta local de IDs USB confirmados: tools/check_wifi_adapter.py. Não instala nada, não liga ao carro, não procura dispositivos automaticamente.
- Verificações offline: scripts/test_custom_pt.py e src/idrive/test_custom_settings_host.cpp.

## O que já tens sem instalar esta edição
Com o carro estacionado, mantém BACK premido, prime OPTION e entra em Settings:
- Connections > Bring session to front > Only at startup (ou Always, se pretenderes que abra a cada ligação de uma sessão). O arranque automático depende da ligação do telefone.
- Connections > Wireless: marca o iPhone emparelhado com o carro e usa um adaptador USB compatível.
- Display > Layout > Full screen; o firmware atual dá suporte a 1280x480 neste modo, não garante compatibilidade com qualquer ecrã físico de 10,5".
- Display > Overlay: Trip, Vehicle, All ou None. A disponibilidade dos valores depende do veículo.
- Interaction > Forward controller buttons: MEDIA, TEL, NAV, pressão longa do controlador.
- Navigation > Show directions in cluster / HUD: depende do quadrante/HUD existente.
- O sistema passa a imagem para a câmara/PDC original quando necessário e regressa ao CarPlay. Uma câmara nova requer hardware e integração compatíveis; este código não cria uma entrada física de vídeo.

Adaptadores confirmados nesta tag:
| Modelo | VID:PID |
| --- | --- |
| Archer T3U | 2357:012d |
| Archer T3U Nano | 2357:012e |
| Mercusys MA30N | 2c4e:010a |
| Archer T2U Nano | 2357:011e |

Confirma o ID de hardware no Gestor de Dispositivos do Windows antes de comprar.
Exemplo (no PC, com Python instalado): python tools/check_wifi_adapter.py 2357:011e
T2UB Nano não é o mesmo modelo; não está confirmado sem o ID e um driver compatível.

## Vídeo, AirPlay e mapas
O transporte AirPlay de CarPlay em src/carplay/cp_airplay.c e cp_screen.c é parte da sessão CarPlay. Não basta anunciar um ícone de vídeo para reproduzir YouTube, Netflix ou IPTV. Não se implementou AirPlay genérico, espelhamento do iPhone nem reprodução de vídeo independente.
Uma implementação futura exigiria um recetor de vídeo separado, compatibilidade do protocolo, gestão de áudio, testes de descodificação e interbloqueio robusto. O F31 é manual: não se deve pressupor a existência de uma posição P. O vídeo teria de ser desligado automaticamente sempre que não fosse possível confirmar imobilização e estacionamento seguro, e câmara/PDC/avisos teriam prioridade. Não se altera a proteção de vídeo em andamento, nem se contorna DRM.
Os mapas BMW NEXT são outro produto e não são substituídos por esta edição.

## Testes locais
  python scripts/test_custom_pt.py
  g++ -std=gnu++98 -Wall -Wextra src/idrive/test_custom_settings_host.cpp -o /tmp/nbt-settings-test
  /tmp/nbt-settings-test
  g++ -std=gnu++98 -Isrc/remote -Isrc/android_auto/knob/ref src/remote/test_remote_host.cpp -lz -o /tmp/nbt-remote-test
  /tmp/nbt-remote-test

A geração de recursos e os testes host não validam a interface no ecrã real. A compilação integral para QNX 6.5 exige as dependências privadas indicadas em docs/DEVELOPMENT.md (SDK/licença, bibliotecas HMI do próprio NBT, outros ficheiros locais legítimos). Não estão incluídas no ZIP. O teste integral do instalador precisa de um payload compilado e não pôde terminar aqui. Não enviar credenciais ou bibliotecas privadas para repositórios públicos.

## Antes de qualquer instalação futura
Não instalar este ZIP. O procedimento futuro, a efetuar por um técnico com meios de recuperação, deve primeiro compilar a edição, testar em emulador/bancada, guardar a versão funcional e validar recuperação A/B e desativação de emergência do projeto. Preservar a versão ativa, definições e emparelhamento. Não usar Uninstall ou modificar SRM por tentativa, especialmente quando não existe cabo ENET.
A versão original e as respetivas instruções encontram-se em https://github.com/valinet/nbt-aacp/releases/tag/v2026.12.25.154-0d6c4616.

## Club18 DEV 0.2 — 30/12/2026
Nova revisão da edição PT-PT. Não é um pacote de instalação; não foi compilada para QNX.

### Alterações concretas
- Instalador Windows/Python com título que identifica CarPlay e Android Auto, textos em PT-PT por omissão e idiomas originais disponíveis através de CLUB18_LANG=en ou de.
- A pen precisa de ser selecionada explicitamente (sem escolher automaticamente a primeira unidade).
- Confirmação adicional para SRM e substituição de UPD12345.BIN; desinstalação com aviso sobre SSH na porta 31; janela protegida contra fecho durante a operação.
- Recusa escrita numa unidade Windows não FAT32 quando não é pedida formatação, falta de espaço, pen de recuperação, ação USB desconhecida ou outra atualização UPD*.BIN coexistente. A formatação direta volta a validar que a unidade é amovível. A saída para uma pasta continua permitida para desenvolvimento; não constitui verificação do sistema de ficheiros da pen.
- Ferramenta local tools/club18_usb.py: verificação SHA-256 e criação do marcador de recuperação numa pen separada, sem ligação ao carro e sem criar firmware.

### Ferramentas locais (Python 3.8+)
  python tools/club18_usb.py verificar "D:\UPD12345.BIN"
  python tools/club18_usb.py verificar "D:\UPD12345.BIN" --sha256 HASH_DE_REFERENCIA
  python tools/club18_usb.py recuperacao "E:\\" --confirmar-pen-dedicada-fat32
Confirme a letra da pen FAT32 dedicada antes de executar a última operação. Não é feita formatação; a ferramenta não confirma FAT32 por si própria. Não misture recuperação e instalação. O marcador de emergência não garante recuperação. Um hash coincidente não garante origem, segurança ou compatibilidade.

### Testes realizados nesta revisão
- scripts/test_club18.py: 10 testes Python aprovados (usam pastas temporárias e volumes simulados; nada escrito num carro ou USB físico).
- scripts/test_custom_pt.py: 3 testes aprovados.
- src/idrive/test_custom_settings_host.cpp: aprovado.
- src/remote/test_remote_host.cpp: 210 verificações, zero falhas.
- Interface gráfica Windows, SRM e comportamento físico do NBT: não testados.
- Teste integral installer/test_installer_guard.py: necessita de payload real, indisponível neste ambiente.

### Plano de validação antes de criar um instalador
1. Confirmar a versão de origem, preparar SDK QNX 6.5 licenciado e bibliotecas HMI do NBT, submódulos externos e restantes dependências legítimas descritas em docs/DEVELOPMENT.md. Nunca publicar segredos ou ficheiros privados.
2. Compilar em ambiente isolado, executar testes upstream e verificar a criação do pacote e reversão em simulador ou bancada. Verificar os recursos portugueses no ecrã, textos truncados e navegação com iDrive.
3. Testar no NBT de bancada com o firmware L15184A: arranque, cabo, Wi-Fi, chamadas, música, GPS, comandos, regresso à interface normal, câmara/PDC e eventos de marcha-atrás. Validar o perfil de caixa manual; não assumir posição P.
4. Apenas depois, com meios profissionais de recuperação e alimentação estabilizada, avaliar a instalação numa unidade real com o slot não ativo preservando o anterior.
5. Sem validação, manter a instalação atual funcional. Não alterar SRM, drivers, mecanismos de arranque, limites de segurança ou o sistema de vídeo em andamento.

### Funcionalidades futuras, ainda não implementadas
- Logótipo próprio e novo aspeto: requer teste e renderização dos recursos HMI; não alterado nesta revisão.
- AirPlay independente e vídeo estacionado: requer um recetor compatível e segurança validada para caixa manual; não implementado.
- Novos adaptadores Wi-Fi: requer chipset/ID USB, firmware legítimo e driver portado/testado; não adicionar IDs fictícios.
- Melhorias de câmara, HUD, ecrãs de 10,5 polegadas e estabilidade real: dependem de equipamento e testes. Não se promete compatibilidade universal.
