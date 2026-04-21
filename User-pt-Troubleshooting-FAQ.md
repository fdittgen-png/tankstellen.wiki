# Resolução de Problemas e FAQ

## "Nenhum preço encontrado"

1. **Verifica o teu país.** Definições → País. Um perfil guardado para a Alemanha chamará a API alemã; se estás a viajar para França, muda de país.
2. **Verifica a ligação.** Offline → sem preços em tempo real. A aplicação recorre aos últimos preços conhecidos em cache (marcados como desatualizados a vermelho).
3. **Indisponibilidade da API do país.** APIs governamentais caem por vezes. Tenta de novo dentro de alguns minutos. Consulta [downdetector](https://downdetector.com) ou a página [GitHub Issues](https://github.com/fdittgen-png/tankstellen/issues).
4. **Cache desatualizada.** Puxa para atualizar ou toca no botão de atualização. A aplicação tenta a API de novo.

## Alemanha: "Chave de API em falta" ou "Chave de API inválida"

- Precisas de uma chave de API **gratuita** em [creativecommons.tankerkoenig.de](https://creativecommons.tankerkoenig.de/).
- O formato da chave é um UUID: `00000000-0000-0000-0000-000000000002`.
- Cola-a em **Definições → Chaves de API → Alemanha**.
- Se continuar a falhar, a chave pode ter sido limitada por uso intenso. O serviço impõe limites por chave — não partilhes chaves publicamente.

## A localização está "desconhecida" ou o GPS nunca fixa

- Abre Definições Android → Localização → liga. Dá à aplicação a permissão **Enquanto em uso**.
- Dentro de casa? O GPS não consegue fixar em interiores. Sai ou usa a pesquisa por código postal.
- Se a aplicação disser *"Apenas localização aproximada"* — ativa localização precisa nas definições do sistema.

## O roteamento é lento ou falha

- O serviço de roteamento (OSRM) é público e por vezes lento.
- Tenta novamente. A aplicação coloca a polilinha em cache, por isso a segunda tentativa é geralmente instantânea.
- Se vês timeouts consistentemente, abre um issue com a partida/destino da rota que usaste.

## O adaptador OBD2 não liga

**Nada encontrado durante a pesquisa:**

- A ignição do carro tem de estar **ligada** (acessórios ou run, não off). Motor a trabalhar está bem.
- O LED do adaptador tem de estar ligado e fixo (azul para a maioria dos modelos). Se estiver a piscar ou desligado, volta a encaixá-lo.
- O Bluetooth tem de estar ativo no telemóvel.
- Android 12+: concedeste **Bluetooth Scan** e **Bluetooth Connect**? Abre Definições Android → Aplicações → Tankstellen → Permissões.
- Android 11-: a aplicação precisa de permissão de **Localização** para enumerar dispositivos BLE (uma peculiaridade do SO — a aplicação nunca regista a tua localização para isto).

**Adaptador visível mas a ligação falha:**

- Erro *"Unresponsive"* — clone barato. Espera 30 s, tenta novamente. Tenta arrancar totalmente o motor por um momento.
- Erro *"Protocol init failed"* — chip ELM327 contrafeito. Tenta um modelo diferente de adaptador; o vLinker FS é uma opção barata fiável.
- Erro *"Permission denied"* — concede novamente nas definições do sistema; alguns Androids esquecem as permissões de Bluetooth após reiniciar.

**Liga mas o conta-quilómetros lê 0 ou errado:**

- O teu carro pode não expor o PID A6. A aplicação tenta novamente com o PID 31 e o Mode 22 do fabricante (baseado em VIN).
- Alguns carros europeus mais antigos (pré-2008) não expõem o conta-quilómetros através de OBD2. Terás de o introduzir manualmente.

## As notificações não disparam para alertas de preço

- Notificações do sistema ativas? Definições Android → Aplicações → Tankstellen → Notificações → **Permitir**.
- Telemóvel em modo ultra-poupança de bateria? Os modos agressivos de poupança de energia do Android matam o WorkManager. Adiciona a aplicação à lista permitida: Definições → Bateria → *sem restrições*.
- O telemóvel estava offline à hora da verificação agendada. A verificação corre na próxima janela de rede.
- O preço ainda não desceu abaixo do limite definido.

## O widget do ecrã inicial não atualiza

- O Android limita as atualizações de widgets a uma vez a cada 30 min no mínimo. É uma política do sistema.
- O widget usa a mesma cache que a aplicação. Abre a aplicação e puxa para atualizar para forçar uma atualização.

## A aplicação falha ao arrancar

- Verifica **Definições → Limpar cache** (através das definições de sistema do Android).
- Se a falha persistir, abre um issue com: versão do Android, modelo do telemóvel, versão da aplicação (a partir de Definições → Sobre) e o relatório de falha mais recente (a aplicação oferece **Reportar** no próximo arranque).

## Como faço cópia de segurança dos meus dados?

**Definições → Dados → Exportar todos os dados** → ficheiro JSON. Guarda-o num local seguro. Ao reinstalar, *Importar* no mesmo ecrã.

Utilizadores de TankSync não precisam de fazer isto — os dados vivem na tua instância Supabase.

## O mapa mostra tiles cinzentos / em branco

- Acontece esporadicamente em ligações fracas.
- Desliza para baixo para atualizar o mapa.
- Se persistir depois de fechar e reabrir a aplicação, os servidores de tiles do OpenStreetMap podem estar a impor limites; tenta dentro de alguns minutos.

## Como apago todos os meus dados?

**Definições → Dados → Repor aplicação**. Apaga cada box local Hive e limpa o armazenamento seguro. Irreversível. Se usas o TankSync, elimina primeiro a tua conta do servidor: **Definições → TankSync → Eliminar conta**.

## Posso usar a aplicação offline?

Parcialmente. Os favoritos funcionam offline (últimos preços conhecidos são mostrados). As pesquisas requerem uma chamada de rede — não podes descobrir novas estações sem uma. Os mapas guardam em cache os tiles que visualizaste recentemente, por isso áreas que já visitaste carregam.

---

## Mais ajuda

- **Reportar um bug:** [github.com/fdittgen-png/tankstellen/issues](https://github.com/fdittgen-png/tankstellen/issues) — usa o modelo Bug Report.
- **Pedir uma funcionalidade:** modelo Feature Request, ou discute primeiro em [Discussions](https://github.com/fdittgen-png/tankstellen/discussions).
- **Questões de privacidade:** consulta [PRIVACY.md](https://github.com/fdittgen-png/tankstellen/blob/master/PRIVACY.md).
