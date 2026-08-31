# Privacidade, dados e sincronização

As promessas de privacidade do Sparkilo são verificáveis, e esta é a página onde as verifica.

---

## Privacidade por omissão

<img src="guide/privacy-dashboard-1.jpg" width="340" alt="Cabeçalho do painel de privacidade: os seus dados pertencem-lhe, perfil, chaves API, estado de sincronização">

*Definições → Privacidade e dados → **Painel de privacidade**. Tudo o que a aplicação guarda, num ecrã legível.*

Em concreto:

- **Sem Google Play Services. Sem Firebase. Sem Google Analytics. Sem identificadores publicitários.**
- **Sem SDK de rastreio de terceiros** — o `pubspec.yaml` público não tem dependências de analítica.
- **Sem conta necessária.** A aplicação é plenamente funcional sem ela.
- **Local-first.** Tudo fica no telemóvel até ativar algo.
- **Consentimento antes do tratamento**, mais uma explicação em linguagem clara *antes* de cada pedido do sistema.
- **Código aberto, MIT.** Os próprios testes do projeto falham se a política e o código divergirem.

### O que sai realmente do telemóvel

| Dado | Para quem | Quando | Evitável? |
|---|---|---|---|
| Coordenadas de pesquisa ou código de região | O fornecedor oficial do seu país | Em cada pesquisa em direto | Pesquisar por código postal em vez de GPS |
| Área do mapa + IP | O proxy UE de mosaicos do programador, que obtém do OpenStreetMap | Uso do mapa | Desligar o proxy — o OpenStreetMap passa a ver o seu IP diretamente |
| O seu IP | logo.clearbit.com | Só se ativar os logótipos online | Deixar desligado (omissão) |
| Rastos de falha expurgados | Sentry | Só com *Relatório de erros* ativado | Desligado por omissão |
| As suas linhas sincronizadas | A base TankSync que escolheu | Só com TankSync ativo | Desligado por omissão |

**A sua identidade nunca faz parte de um pedido de preços**, e o programador não opera qualquer servidor que guarde as suas pesquisas.

---

## Quem é o responsável pelo tratamento

Depende inteiramente de como usa o TankSync:

| Modo | Responsável |
|---|---|
| **Sem TankSync** *(omissão)* | **Só você.** Nada reside em qualquer servidor operado pelo programador |
| **O seu projeto Supabase** | **Você** — o programador nunca o vê |
| **A base de um grupo** | **O proprietário do grupo** que opera esse projeto |
| **Sparkilo Community** | **O programador, Florian DITTGEN** ([fdittgen@gmail.com](mailto:fdittgen@gmail.com)); Supabase, Inc. é subcontratante; alojado na UE (AWS eu-central-1, Frankfurt) |

A aplicação indica o caso aplicável **antes** de ligar, e de novo no painel.

---

## O que está guardado no seu telemóvel

<img src="guide/privacy-dashboard-2.jpg" width="340" alt="Dados neste dispositivo: favoritos, notas, perfis de pesquisa, entradas em cache, chave API, armazenamento estimado">

*Contadores, não garantias vagas. « Mostrar 5 linhas vazias » abre as categorias que agora não contêm nada.*

Tudo reside em **bases Hive cifradas**; a chave está no Android Keystore / Porta-chaves do iOS.

| Caixa | Conteúdo |
|---|---|
| `settings` | Configuração, país, idioma, unidades |
| `profiles` | Os seus perfis de pesquisa |
| `favorites` | Postos guardados com todos os seus dados |
| `cache` | Respostas de API e itinerários em cache |
| `priceHistory` | Os registos locais de preços de 30 dias |
| `price_snapshots` | Instantâneos para uso offline e para o widget |
| `alerts` | As suas regras de alerta |
| `service_reminders` | Lembretes de manutenção |
| `obd2Baselines` | Referências de consumo por veículo |
| `obd2TripHistory` | Viagens: rota, velocidade, sensores |
| `obd2_supported_pids` / `obd2_negotiated_protocol` | Caches das capacidades do adaptador |

As chaves API, o token do GitHub e a sessão TankSync vivem no cofre de hardware, não no Hive.

<img src="guide/privacy-dashboard-3.jpg" width="340" alt="Continuação dos contadores: alertas, postos seguidos, itinerários, entradas em cache, indicadores de chaves">

*Continua — incluindo se um campo de chave está preenchido, sem nunca mostrar a chave.*

---

## Permissões

| Permissão | Para quê | Recusável? |
|---|---|---|
| **Localização** *(durante a utilização)* | Pesquisa por perto, início de itinerário, gravação | Sim — usar um código postal |
| **Localização** *(« Permitir sempre »)* | **Só** a gravação automática OBD2, para a rota continuar com o ecrã apagado | Sim — iniciar as viagens à mão |
| **Pesquisa + ligação Bluetooth** | Emparelhamento do adaptador | Sim — o OBD2 é opcional |
| **Notificações** | Alertas de preço | Sim — os alertas não disparam |
| **Câmara** | OCR no dispositivo de bombas, talões e QR | Sim — escrever à mão |
| **Internet** | Chamadas de preços e mapa | Necessária |

Até ao Android 11 o sistema exige a **localização** para qualquer varredura Bluetooth — regra da plataforma, não uma decisão de rastreio. Qualquer permissão pode depois ser revogada nas definições do sistema; a funcionalidade correspondente simplesmente para.

---

## Consentimentos

<img src="guide/sync-and-account.jpg" width="340" alt="Sincronização e conta com a entrada Consentimentos a explicar onde ficam as viagens">

*Os consentimentos aparecem com a **data em que os deu** e a **versão da política** que viu — o registo de auditoria que o RGPD exige.*

Retirar um para imediatamente esse tratamento; os tratamentos anteriores continuam lícitos. Os consentimentos de sincronização na nuvem e de viagens estão junto dos restantes, para que o quadro completo esteja no mesmo sítio.

---

## Utilizadores bloqueados

<img src="guide/privacy-dashboard-4.jpg" width="340" alt="Secção de utilizadores bloqueados e bloco de sincronização com o interruptor de perfis aprendidos">

*O conteúdo partilhado por uma conta bloqueada fica escondido neste dispositivo. O bloqueio é local — não denuncia a conta.*

---

## TankSync (sincronização na nuvem opcional)

Mediante ativação. Desativado significa que nada é guardado em servidor algum, em lado algum.

### Três formas de implantação

1. **Sparkilo Community** — a base partilhada operada pelo programador (Supabase, UE/Frankfurt). A sua conta é um UUID aleatório; pode associar um e-mail para lhe aceder de outro dispositivo. Os relatos comunitários e as avaliações partilhadas publicamente são legíveis por qualquer utilizador autenticado.
2. **O seu projeto Supabase** — o esquema SQL e as Edge Functions estão no repositório. É você o responsável e mantém a propriedade plena.
3. **A base de um grupo** — ligue-se ao projeto de familiares ou amigos. Essa pessoa é a responsável.

### Configuração

**Definições → Sincronização e conta → Ativar.** Para Community, leia o QR do wiki ou cole URL e chave anon; para um projeto próprio ou de grupo, cole URL do projeto e chave anon. Ambos ficam no cofre de hardware, e os endpoints em HTTP simples são recusados.

> **Quem se auto-aloja:** após uma atualização o ecrã pode avisar que o seu **esquema está desatualizado**. Volte a correr o SQL de instalação oferecido — caso contrário a sincronização das novas tabelas falha **em silêncio**, o que é bem pior do que um erro visível.

### O que é sincronizado

Favoritos · alertas de preço · postos ignorados · avaliações (com indicador de privacidade por avaliação: local / privada sincronizada / partilhada publicamente) · itinerários · veículos incluindo VIN e identificador do adaptador · abastecimentos e registos de carregamento · referências de consumo · relatos comunitários e de conteúdo que submeta.

**As viagens são à parte.** A sua sincronização continua opcional *mesmo depois* de ativar o TankSync. Uma vez ativada, só as viagens futuras sincronizam até tocar também em **Recuperar**. No servidor os resumos ficam até os apagar; as amostras GPS detalhadas são purgadas ao fim de 90 dias.

Cada tabela é protegida por segurança ao nível da linha: uma conta só pode ler ou apagar as suas próprias linhas. As avaliações partilhadas e os relatos comunitários são as únicas linhas visíveis a outros utilizadores autenticados.

### Conflitos

**O local ganha sempre.** A sincronização acrescenta e atualiza, mas nunca apaga em silêncio — só o seu apagamento explícito provoca um apagamento no servidor, que depois se propaga aos seus outros dispositivos.

---

## Exportação, cópia e apagamento

<img src="guide/privacy-dashboard-5.jpg" width="340" alt="Exportar todos os dados em ZIP, JSON, CSV, guardar o registo de erros e apagar tudo">

*Quatro exportações e um botão vermelho irreversível, no mesmo sítio.*

| Ação | O que obtém |
|---|---|
| **Exportar todos os meus dados (ZIP)** | Um JSON legível por máquina por categoria — favoritos, alertas, perfis, itinerários, histórico de preços, veículos, abastecimentos, viagens com amostras GPS e um GPX por viagem, referências, lembretes, registos de carregamento e o seu registo de consentimento — mais cada tabela do servidor se o TankSync estiver ligado |
| **Exportar em JSON / CSV** | O mesmo conteúdo num ficheiro plano |
| **Guardar o registo de erros** | Rastos expurgados — sem e-mails, coordenadas, chaves ou tokens — escritos nas Transferências para um relatório. Nada é enviado automaticamente |
| **Apagar tudo** | Limpa o dispositivo e devolve a aplicação ao estado de primeiro arranque. Irreversível |

Todas as exportações vão para a pasta **pública de Transferências**, para que qualquer gestor de ficheiros as encontre; uma mensagem confirma o nome.

Para um instantâneo restaurável em vez de uma exportação de dados, use **Definições → Cópia de segurança e restauro** — ver [Referência de definições](User-pt-Settings-Reference#cópia-de-segurança-e-restauro).

---

## Os seus direitos ao abrigo do RGPD

Cada direito dos artigos 15.º a 22.º tem um botão. Sem necessidade de pedido de apoio.

- **Acesso** — o painel lista cada categoria no dispositivo e, se ligado, cada linha da sua base TankSync.
- **Portabilidade** — *Exportar todos os meus dados*.
- **Retificação** — edite qualquer entrada no local; a alteração sincroniza se o TankSync estiver ativo.
- **Apagamento**
  - *Dispositivo:* **Apagar tudo**.
  - *Servidor:* **Sincronização e conta → Transparência de dados → Eliminar conta** apaga cada linha sua **numa transação** — favoritos, alertas, postos ignorados, relatos de preço e conteúdo, veículos, abastecimentos, itinerários, referências, avaliações, viagens, partilhas de viagem dadas e recebidas, definições de sincronização, registos de apagamento e a sua linha de utilizador — e depois a própria identidade da conta, e-mail associado incluído. Se alguma tabela não puder ser apagada, a aplicação **diz-lhe qual** em vez de proclamar sucesso.
  - *Itens isolados:* tudo é apagável individualmente; **Esquecer todas as viagens sincronizadas** limpa só as linhas de viagens.
- **Retirada do consentimento** — Definições → Privacidade e dados; o tratamento cessa de imediato.
- **Limitação / oposição** — desligue o TankSync, a sincronização de viagens, o proxy de mosaicos ou os diagnósticos; revogue permissões nas definições do sistema.
- **Reclamação** — junto de uma autoridade de controlo, em particular a da sua residência, local de trabalho ou da alegada infração. O programador gostaria de poder resolver primeiro: [fdittgen@gmail.com](mailto:fdittgen@gmail.com).

Se já não conseguir abrir a aplicação, peça o apagamento por e-mail a partir do endereço associado à conta. **Uma conta anónima nunca associada a um e-mail não pode ser identificada por ninguém — nem pelo programador — sem o dispositivo que a criou.** É o preço de não lhe pedirem registo.

Texto integral: **[Política de privacidade v3, 29 de agosto de 2026](https://fdittgen-png.github.io/tankstellen/privacy-policy/)**, disponível nos 23 idiomas da aplicação. A aplicação regista a que versão consentiu e volta a mostrá-la sempre que mudar.

---

<details>
<summary>Vista completa — painel de privacidade, página inteira</summary>

<img src="guide/full/privacy-dashboard.jpg" width="420" alt="Painel de privacidade completo montado a partir de cinco capturas">

</details>

---

**Ver também:** [Referência de definições](User-pt-Settings-Reference) · [Como funciona o Sparkilo → Onde vivem os seus dados](User-pt-How-It-Works#onde-vivem-os-seus-dados)
**Seguinte:** [Resolução de problemas e FAQ →](User-pt-Troubleshooting-FAQ)
