# projeto-skill dioagent
Especialização defensiva para explorar análises de vulnerabilidades de aplicações e infraestrutura em ambientes autorizados.

# Skill: vulnerability-analysis

Skill defensiva para orientar o DIO Agent na análise de vulnerabilidades em aplicações e infraestrutura autorizadas.

## Por que ela existe?

Uma resposta tecnicamente correta pode ser inadequada se ignorar o ambiente, o impacto ou a autorização. Esta skill faz o agente começar pelo contexto, separar evidências de hipóteses e terminar com correções priorizadas e validação.

## Como funciona

O `SKILL.md` contém o fluxo que o agente deve seguir:

1. confirmar autorização, escopo e limites;
2. entender o ativo e os dados envolvidos;
3. identificar achados com evidências;
4. avaliar impacto, probabilidade e severidade;
5. recomendar correções;
6. propor validação segura;
7. registrar limitações.

## Limitações

Este projeto é um material educacional. A análise do agente não substitui revisão especializada, testes independentes ou processo formal de gestão de vulnerabilidades. A ausência de achados em uma revisão não comprova ausência de falhas.

## Aprendizado

No código original, username e password eram interpolados diretamente na instrução SQL (app.py, linha 12 original). Se essa consulta fosse executada com
dados controlados pelo atacante, ele poderia alterar a lógica das condições da consulta — por exemplo, contornar uma verificação de autenticação ou acessar
dados, conforme as permissões do banco e o uso posterior do resultado.

## Impacto potencial

Confidencialidade e integridade; disponibilidade também pode ser afetada dependendo das operações permitidas. A exploração depende de a
consulta ser executada e de haver um caminho acessível ao atacante. Esses requisitos não estão demonstrados no arquivo.

## Avaliação

Risco condicionalmente alto se integrado a uma aplicação exposta e executado com privilégios amplos; severidade crítica não demonstrada.
MITRE ATT&CK: T1190 — Exploit Public-Facing Application, aplicável se a falha estiver em uma aplicação pública. Essa técnica descreve o vetor de exploração de aplicações expostas; não é uma classificação específica de SQL injection.

## Correção aplicada

Em examples/sql-injection/app.py:8-13, a consulta agora recebe os valores separadamente usando placeholders ?. Também ajustei a função
para receber uma conexão existente. Adicionei testes em examples/sql-injection/test_app.py para verificar que entrada com sintaxe SQL é tratada como dado e
que credenciais válidas continuam funcionando.

## Validação

Os dois testes passaram com python -m unittest -v test_app; python -m py_compile app.py test_app.py também passou. Não executei uma suíte
completa do projeto.

## Recomendação adicional

O arquivo não comprova como as senhas são armazenadas. Se forem salvas em texto puro, isso é um risco separado: armazene hashes de
senha com salt usando Argon2id ou scrypt e verifique o hash após buscar o usuário. Também limite os privilégios da conta do banco.

## Evidências

<img width="903" height="208" alt="image" src="https://github.com/user-attachments/assets/4e313304-77e6-4de0-85e0-35b911ebf154" />

<img width="1106" height="478" alt="image" src="https://github.com/user-attachments/assets/789d07e6-55b4-4083-94f0-846f7aa90602" />

<img width="916" height="474" alt="image" src="https://github.com/user-attachments/assets/50f0cdd8-9aa2-4dd3-889d-39773fa0af54" />

<img width="538" height="485" alt="image" src="https://github.com/user-attachments/assets/df5f6763-30fe-4ca0-b54f-90cd283e6084" />

<img width="925" height="445" alt="image" src="https://github.com/user-attachments/assets/a1a2f916-12de-43f3-b94f-0a1a5c7908e6" />

<img width="1064" height="338" alt="image" src="https://github.com/user-attachments/assets/c6612d19-855b-4776-a97b-cd2166f18994" />

<img width="858" height="325" alt="image" src="https://github.com/user-attachments/assets/0c6073e6-8caf-4f47-9284-89de6ba60f9d" />


<img width="1083" height="383" alt="image" src="https://github.com/user-attachments/assets/45df0aca-9b04-42e2-873b-18176d8f873a" />

<img width="1099" height="327" alt="image" src="https://github.com/user-attachments/assets/195dee3b-934f-4e06-ba66-f53c740915d1" />


