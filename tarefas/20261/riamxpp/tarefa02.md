# Tarefa 02 - Teste de Unidade
**Riam Stefesom** 
**Github: riamxpp**
**Email: riamstefeson616@gmail.com**

## Linguagem de Programação
**Python - Django**
**Javascript - React.js**

## Framework para teste em Django - TestCase

**O framework de testes do Django é uma extensão poderosa do módulo unittest padrão do Python, projetado especificamente para lidar com as camadas de uma aplicação web. Ele automatiza tarefas complexas, como a criação de bancos de dados temporários e a simulação de requisições de usuários, permitindo que você valide desde regras de negócio simples até fluxos complexos de navegação.**
**Resumo do Framework de Testes**
  * Isolamento e Segurança: Para cada execução de teste, o Django cria um banco de dados novo (em memória para SQLite) e executa cada teste dentro de uma transação que sofre rollback ao final, garantindo que os testes não interfiram uns nos outros.
  * Hierarquia de Classes: Oferece diferentes classes base dependendo da necessidade:
    * SimpleTestCase: Para testes que não exigem interação com o banco de dados.
    * TestCase: A mais comum, ideal para testes de unidade e integração com suporte a transações.
    * LiveServerTestCase: Lança um servidor real em background, útil para testes com ferramentas como o Selenium.
  * Ferramentas Integradas: Inclui um Client para simular navegadores e métodos de verificação (asserts) específicos para HTML, redirecionamentos e templates.
**[TestCase](https://tester.nette.org/pt/testcase).**

## Framework para testes React - Jest

**O Jest é um framework de testes em JavaScript mantido pela Meta (ex-Facebook), criado originalmente para testar aplicações React. Ele se tornou o padrão da indústria por ser uma solução "tudo-em-um" (zero config), o que significa que ele já vem com quase tudo que você precisa (executor, biblioteca de asserções e mocks) sem exigir configurações complexas.**
**Resumo do Jest**
* Diferente de outras ferramentas, o Jest já inclui uma biblioteca de expectativas (expect), suporte a mocks (para simular funções e APIs) e ferramentas de cobertura de código (code coverage).
* Modo Watch Inteligente: Ele consegue identificar quais arquivos foram alterados e executar apenas os testes relacionados a essas mudanças, poupando muito tempo durante o desenvolvimento.
* Snapshots: Uma funcionalidade famosa que permite "tirar uma foto" do estado de um componente ou dado. Se algo mudar no futuro, o Jest te avisa, ajudando a evitar regressões visuais ou de lógica.
* Execução Paralela: Para garantir velocidade, ele executa os testes em processos paralelos, otimizando o uso do processador.
**[Jest](https://jestjs.io/pt-BR/).**

## Visual studio Code

**O Visual Studio Code (VS Code) é um editor de código leve, porém extremamente poderoso, que se destaca justamente por sua arquitetura de depuração. Enquanto editores simples dependem apenas de console.log, o VS Code possui um ambiente de depuração completo que permite observar o comportamento interno do seu código em tempo real.**

### Principais Ferramentas de Debug Integradas
* Barra Lateral de Run and Debug: Localizada à esquerda, ela exibe as seções essenciais durante uma sessão ativa:
  * Variables: Mostra o valor de todas as variáveis no escopo atual.
  * Watch: Permite que você "monitore" expressões ou variáveis específicas manualmente.
  * Call Stack: Exibe a "pilha de chamadas", mostrando exatamente qual função chamou qual, permitindo navegar pelo histórico da execução.
  * Breakpoints: Lista todos os pontos de parada configurados no projeto.
* Breakpoints (Pontos de Parada): Você pode clicar ao lado do número da linha para criar uma "bolinha vermelha" onde o código deve pausar. Existem tipos avançados como:
  * Condicionais: O código só pausa se uma condição específica for verdadeira (ex: i == 10).
  * Logpoints: Envia uma mensagem para o console sem pausar a execução, ideal para depurar sem interromper o fluxo.
* Barra de Ferramentas Flutuante: Quando o código pausa, surge uma barra no topo com os controles de navegação:
  * Continue (F5): Segue até o próximo breakpoint.
  * Step Over (F10): Executa a próxima linha sem entrar em funções internas.
  * Step Into (F11): Entra dentro da função na linha atual para ver seu detalhamento.
  * Step Out (Shift+F11): Finaliza a função atual e volta para quem a chamou.
* Debug Console (Console de Depuração): Não é apenas para ver erros; é um console interativo onde você pode digitar comandos, alterar valores de variáveis "ao vivo" e testar funções enquanto o código está pausado.

**[Tutorial CRUD com testes](https://www.youtube.com/watch?v=gLfEa-3cvKw).**

**Mocks são objetos "falsos" que simulam o comportamento de objetos reais de forma controlada. Em testes de unidade, eles servem para isolar a parte do código que você está testando de suas dependências externas (como bancos de dados, APIs, sistemas de arquivos ou outras classes complexas).**

## Resumo sobre Mock Objects
  * Objetivo Principal: Garantir que o teste falhe apenas se houver erro na lógica da unidade testada, e não por causa de um erro em um serviço externo.
  * Substituição de Comportamento: Você define antecipadamente o que o Mock deve retornar. Por exemplo: "Quando a função get_user_balance for chamada, retorne sempre 100.00", sem precisar consultar o banco de dados real.
  * Verificação de Expectativas: Além de retornar valores, Mocks permitem verificar se uma função foi chamada, quantas vezes e com quais argumentos (ex: "Garanta que a função de enviar e-mail foi disparada exatamente uma vez").
  * Velocidade e Confiabilidade: Como não acessam a rede ou o disco, testes com mocks são extremamente rápidos e não falham por instabilidades de conexão.

## CRUD - Funcionários (users)

**O CRUD é o de funcionários, ele é o responsável por criar usuários, sejam eles funcionários simples ou gerentes (admins)**
 * Registro de funcionários
 * Visualização de funcionários
 * Atualizações de funcionários
 * Deletar funcioários

**Por enquanto tive uma ótima experiência com os testes no Django. Não precisei configurar nada pois já vem tudo pré-configurado, basta apenas começar a criar seus testes. Fiz uso do Gemini para me auxiliar nos teste. Criei um para cada funcionalidade do CRUD.**

**[Testes CRUDU user](https://github.com/riamxpp/Oficina-mecanica/blob/main/backend/user/tests.py).**

## Testes de INTEGRAÇÃO X UNITÁRIO
**Nos meu testes utilizei o teste de integração. Um Teste de Integração avalia como diferentes partes do seu sistema funcionam juntas. Quando você executa.**

**Enquanto os testes unitários testa apenas a menor unidade de código (como um único método) de forma totalmente isolada.**