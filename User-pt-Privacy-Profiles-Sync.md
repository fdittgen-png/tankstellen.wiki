# Privacidade, perfis e sincronização

## Privacidade por omissão

A Sparkilo coloca a privacidade em primeiro lugar e é construída **local-first**. Significado concreto:

- **Sem Google Play Services.** Sem Firebase. Sem Google Analytics. Sem identificadores publicitários.
- **Sem SDKs de rastreio de terceiros.** Verifica o `pubspec.yaml` no código fonte — zero dependências de analytics.
- **Não é necessária conta.** A aplicação funciona totalmente sem registo.
- **Local-first.** Tudo o que a aplicação sabe sobre ti vive no teu telemóvel. Só sai o que uma pesquisa ou um mapa precisam, mais o que ativares explicitamente:
  - **A pesquisa** envia as tuas coordenadas de pesquisa (ou a região) à fonte oficial de preços do país onde estás — nunca a tua identidade. Não são guardadas em nenhum servidor operado pelo programador.
  - **O mapa** carrega os mosaicos através de um **proxy de mosaicos** operado pelo programador (Supabase, alojado na UE). O proxy recebe a área visível e o teu endereço IP, obtém os mosaicos do OpenStreetMap e não guarda nada além dos registos habituais do servidor (7 dias). Desativa-o em **Definições → Privacidade** (a build F-Droid nunca o usa) e os mosaicos passam a vir diretamente de tile.openstreetmap.org.
  - **Os logótipos de marcas** vêm incluídos na aplicação. Carregá-los da internet (logo.clearbit.com, que veria o teu endereço IP) está **desligado** a menos que o atives em **Definições → Privacidade**.
  - **Os diagnósticos** são **opt-in**. Relatórios de falhas e rastreios de desempenho só vão para o Sentry se ligares o interruptor *Relatório de erros*; os rastreios são primeiro limpos de emails, coordenadas e tokens.
  - **TankSync** (sincronização na nuvem) é opt-in — ver abaixo.
- **Consentimento RGPD no primeiro arranque**, mais uma explicação em linguagem clara **antes** do pedido do sistema para câmara, Bluetooth e notificações.
- **Código aberto.** Licença MIT. Verifica tu mesmo cada afirmação — os próprios testes da aplicação falham se a política de privacidade e o código divergirem.

## Quem é responsável (responsável pelo tratamento RGPD)

Quem é o "responsável pelo tratamento" dos teus dados nos termos do RGPD depende de como usas o TankSync:

| Modo | Responsável pelo tratamento |
|---|---|
| **Sem TankSync** (predefinição) | **Só tu.** Nada é guardado em nenhum servidor operado pelo programador. |
| **Base de dados privada** | **Tu** — ligas o teu próprio projeto Supabase; o programador nunca vê esses dados. |
| **Aderir a um grupo** | **O dono do grupo** — a pessoa (família, amigos) que opera o projeto Supabase partilhado a que aderes. |
| **Sparkilo Community** | **O programador, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)). A Supabase, Inc. é subcontratante; a base de dados está alojada na UE (AWS eu-central-1, Frankfurt). |

A aplicação diz-te qual o caso aplicável antes de ligares e mostra-o de novo em **Definições → Painel de privacidade**.

## Que dados estão no teu telemóvel

Tudo o que a aplicação usa é guardado localmente em bases de dados Hive encriptadas (a chave vive no Android Keystore / iOS Keychain):

| Box | Conteúdo | Encriptada? |
|---|---|---|
| `settings` | Configuração da aplicação, país, idioma, unidades | Sim (AES) |
| `profiles` | Os teus perfis de pesquisa | Sim |
| `favorites` | Estações guardadas + os seus dados | Sim |
| `cache` | Respostas API em cache, itinerários | Sim |
| `priceHistory` | Registos locais de preços de 30 dias | Sim |
| `price_snapshots` | Instantâneos de preços em cache para o modo offline e o widget | Sim |
| `alerts` | As tuas regras de alerta de preço | Sim |
| `service_reminders` | Os teus lembretes de manutenção | Sim |
| `obd2Baselines` | Linhas base de consumo por veículo | Sim (AES) |
| `obd2TripHistory` | Registos de viagens OBD2 + GPS (rota, velocidade, sensores) | Sim (AES) |
| `obd2_supported_pids` | Que dados OBD2 o teu carro responde (cache do adaptador) | Sim |
| `obd2_negotiated_protocol` | O protocolo OBD2 negociado com o teu adaptador | Sim |

Chaves API (Alemanha, OpenChargeMap, Supabase), o teu token GitHub e a sessão TankSync são guardados no Android Keystore (suportado por hardware) ou no iOS Keychain, não em Hive.

## Permissões explicadas

| Permissão | Porquê | Posso recusar? |
|---|---|---|
| **Localização** (enquanto em uso) | Pesquisa de proximidade, início de rota, gravação de trajeto | Sim — usa código postal em alternativa |
| **Localização** (segundo plano, "Permitir sempre") | Apenas para a **gravação automática** OBD2, concedida separadamente por veículo, para que a rota continue a ser gravada com o ecrã desligado | Sim — inicia os trajetos manualmente |
| **Pesquisa + Ligação Bluetooth** | Emparelhamento de adaptador OBD2 | Sim — OBD2 é opcional |
| **Notificações** | Alertas de preço | Sim — os alertas não disparam |
| **Câmara** | OCR do mostrador da bomba / do recibo (no dispositivo) | Sim — escreve manualmente |
| **Internet** | Chamadas API para preços | Obrigatório |

Antes do pedido do sistema para **câmara**, **Bluetooth** e **notificações**, a aplicação mostra a sua própria explicação breve: porque precisa da permissão e o que acontece se recusares — a decisão é sempre tua no diálogo do sistema. Podes revogar qualquer permissão mais tarde nas definições do dispositivo; a funcionalidade correspondente simplesmente para.

## Perfis

Um **perfil** é um conjunto de preferências: país, tipo de combustível predefinido, raio, ecrã inicial, unidades, comodidades preferidas, veículo, raio de aproximação. Usa perfis se mudas de contexto com frequência:

- "Casa" — Alemanha, E10, raio de 10 km, favoritos como ecrã inicial
- "Trajeto para o trabalho" — França, Diesel, raio de 25 km, mais baratas como ecrã inicial
- "Férias" — Espanha, E10, ecrã inicial mapa, filtro Apple Pay ativo

Alterna perfis em **Definições → Perfis** ou através do chip de perfil no canto superior direito.

Tens sempre pelo menos um perfil — a aplicação cria um por defeito no primeiro arranque.

Os perfis também carregam as preferências de **sobreposição de aproximação** (raio em km + mais próxima vs. mais barata no raio). Vê [Consumo e OBD2 → Sobreposição de aproximação](User-pt-Consumption-And-OBD2#sobreposicao-de-aproximacao).

## Painel de privacidade

**Definições → Painel de privacidade** é o único local onde vês tudo o que a aplicação guarda sobre ti — cada categoria armazenada no dispositivo e, com o TankSync ligado, cada linha da tua base de dados TankSync — e onde vivem a exportação, a eliminação e as superfícies de diagnóstico.

### Guardar registo de erros

O botão de registo de erros está rotulado **Guardar** (costumava ser "Copiar"). Quando tocado, a aplicação escreve os rastreios de erros recentes — saneados, sem emails, sem coordenadas GPS, sem chaves API nem tokens — para um único ficheiro na pasta pública **Transferências** através da folha de partilha / guardar do sistema. Daí podes anexá-lo a uma issue do GitHub ao reportar um bug. Nada é enviado automaticamente.

Existe um fallback para a área de transferência em plataformas em que guardar falha, para que a ação nunca falhe silenciosamente.

### Testar sobreposição de aproximação

Um botão rotulado **Testar sobreposição de aproximação** empurra um estado sintético dentro do raio durante **30 segundos**. Se um trajeto estiver a ser gravado (ou iniciares um), a janela PiP muda para o layout de preço dessa estação de teste, deixa-te verificar que renderiza e limpa automaticamente.

Usa isto para confirmar que a sobreposição de aproximação funciona no teu dispositivo — sem necessidade de conduzir mesmo por uma estação real para a testar.

### As exportações vão para Transferências

Além do botão Guardar, todas as exportações de dados (o ZIP de exportação completa, o CSV do histórico de preços, o GPX de viagens) escrevem para a pasta pública Transferências para que qualquer gestor de ficheiros os possa abrir. O snackbar no ecrã confirma a gravação e mostra o nome do ficheiro.

## TankSync (sincronização na nuvem opcional)

TankSync é um backend Supabase **opcional** que espelha dados selecionados entre os teus dispositivos. É **opt-in**. Desativado = nada é guardado em nenhum servidor. Toda a interface está traduzida em todas as 23 localizações suportadas.

### Três formas de usar

1. **Sparkilo Community** — a base de dados partilhada operada pelo programador (Supabase, UE / Frankfurt). Autenticação anónima: a tua conta é um UUID aleatório; opcionalmente podes associar um endereço de email para reencontrar a conta a partir de outro dispositivo. Os relatórios de preço da comunidade e as avaliações partilhadas publicamente são legíveis por qualquer utilizador autenticado.
2. **Base de dados privada** — implementa o teu próprio projeto Supabase (o esquema SQL + Edge Functions estão no repositório). És tu o responsável pelo tratamento e manténs **total propriedade dos dados**; o programador nunca os vê.
3. **Aderir a um grupo** — liga o projeto Supabase de alguém que conheces (família, amigos). Essa pessoa é a responsável pela base de dados partilhada.

### Configuração

**Definições → TankSync → Ativar**. Depois:

- **Sparkilo Community:** digitaliza o código QR do wiki ou cola o URL + chave anónima manualmente.
- **Base de dados privada / grupo:** cola o URL do projeto + chave anónima.

A chave anónima e a tua sessão são guardadas no Android Keystore / iOS Keychain. Endpoints HTTP não encriptados são recusados.

### O que sincroniza

- Favoritos (estações)
- Alertas de preço
- Estações ignoradas
- Avaliações (com flag de privacidade por avaliação: local / privada-sincronizada / partilhada publicamente)
- Itinerários
- Veículos — incluindo o VIN e o identificador do adaptador OBD2
- Abastecimentos (data, estação, litros, custo, odómetro) e registos de carregamento
- Linhas base de consumo OBD2
- **Trajetos** — viagens OBD2 + GPS **com as suas amostras GPS**. **A sincronização de trajetos é opt-in mesmo depois de o TankSync estar ativado** — alterna o interruptor em **Definições → TankSync → Sincronizar trajetos** se os quiseres espelhar. Desativado por defeito; se ligares mais tarde, apenas as viagens futuras sincronizam até também tocares em **Backfill**. O servidor guarda os resumos das viagens até os eliminares; as amostras GPS detalhadas são apagadas 90 dias depois da viagem.
- Relatórios de preço da comunidade e denúncias de conteúdo que submetes (guardados sob o teu ID pseudónimo)

Cada tabela está protegida por segurança ao nível da linha: uma conta só consegue ler ou eliminar as suas próprias linhas. As avaliações partilhadas e os relatórios de preço da comunidade são as únicas linhas que os outros utilizadores autenticados veem.

### Resolução de conflitos

**O local ganha sempre.** Se mudares um favorito em dois telemóveis em simultâneo, a última escrita em cada telemóvel é canónica para esse telemóvel. A sincronização adiciona/altera mas nunca elimina silenciosamente — apenas a tua ação explícita de eliminar despoleta uma eliminação no servidor, e as eliminações propagam-se aos teus outros dispositivos.

## Exportação e apagamento de dados

**Definições → Painel de privacidade**:

- **Exportar todos os meus dados** → um único ZIP com um JSON legível por máquina por categoria — favoritos, alertas, perfis, itinerários, histórico de preços, veículos, abastecimentos, viagens com as suas amostras GPS mais um GPX por viagem, linhas base, lembretes de manutenção, registos de carregamento e o teu registo de consentimentos — mais uma exportação JSON de cada tabela do servidor se o TankSync estiver ligado. Guardado em Transferências.
- **Exportar histórico de preços** → CSV guardado em Transferências.
- **Eliminar todos os dados** → apaga **tudo** no dispositivo — perfis, favoritos, alertas, histórico de preços, preços em cache, veículos, abastecimentos, viagens gravadas e as suas amostras GPS, linhas base OBD2 e caches do adaptador, lembretes de manutenção, conquistas, rastreios de erros, chaves API, tokens e os dados do widget do ecrã principal — e devolve a aplicação ao estado do primeiro arranque. Irreversível.

## Os teus direitos sob o RGPD

Cada direito dos artigos 15.º a 22.º do RGPD tem um botão na aplicação — sem necessidade de pedido ao suporte:

- **Acesso** — **Definições → Painel de privacidade** mostra cada categoria guardada no dispositivo e, quando ligado, cada linha da tua base de dados TankSync.
- **Exportação (portabilidade)** — **Painel de privacidade → Exportar todos os meus dados** (o ZIP descrito acima).
- **Retificação** — edita qualquer entrada diretamente na aplicação; a alteração sincroniza se o TankSync estiver ligado.
- **Apagamento**
  - *No dispositivo:* **Painel de privacidade → Eliminar todos os dados** (ver acima).
  - *No servidor:* **TankSync → Transparência de dados → Eliminar conta** apaga cada linha que te pertence numa **única transação** — favoritos, alertas, estações ignoradas, relatórios de preço, denúncias de conteúdo, veículos, abastecimentos, itinerários, linhas base, avaliações, viagens, partilhas de viagens dadas ou recebidas, pings de tempo de espera, definições de sincronização, registos de eliminação e a tua linha de utilizador — e depois elimina a própria identidade da conta, incluindo qualquer endereço de email associado. Se alguma tabela não pôde ser apagada, a aplicação diz-te **qual** em vez de afirmar sucesso. Não pode ser desfeito.
  - *Itens individuais:* cada favorito, alerta, veículo, abastecimento, trajeto, relatório de preço e denúncia de conteúdo pode ser eliminado isoladamente; **Esquecer todos os trajetos sincronizados** limpa apenas as linhas dos trajetos, deixando o resto intacto.
- **Retirar o consentimento** — **Definições → Privacidade e dados** lista cada consentimento que deste (localização, TankSync, sincronização de trajetos, diagnósticos, descodificação de VIN online, …) com a data e a versão da política que viste. Desliga um e a aplicação para imediatamente o tratamento correspondente; o tratamento anterior continua lícito.
- **Limitação / oposição** — desliga o TankSync, a sincronização de trajetos, o proxy de mosaicos ou os diagnósticos nas Definições; revoga a permissão de localização, Bluetooth, câmara ou notificações nas definições do dispositivo.
- **Reclamação** — podes apresentar reclamação a uma autoridade de controlo, em particular no Estado-Membro da UE da tua residência habitual, do teu local de trabalho ou do local da alegada infração. O programador agradeceria a oportunidade de tratar primeiro da tua preocupação: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Se já não consegues aceder à aplicação, pede o apagamento por email a partir do endereço associado à tua conta. Uma conta anónima que nunca foi associada a um email não pode ser identificada por ninguém — nem pelo programador — sem o dispositivo em que foi criada.

O texto completo é a **[Política de privacidade v3, 29 de agosto de 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/pt/)** (em português; [original em inglês](https://fdittgen-png.github.io/tankstellen/privacy-policy/) e os 23 idiomas da aplicação). A aplicação regista a versão a que consentiste e volta a mostrar a política sempre que esta muda.

---

**Ver também:** [Começar](User-pt-Getting-Started) (consentimento RGPD no primeiro arranque) · [Consumo e OBD2](User-pt-Consumption-And-OBD2) (sobreposição de aproximação)
**Seguinte:** [Resolução de problemas e FAQ →](User-pt-Troubleshooting-FAQ)
