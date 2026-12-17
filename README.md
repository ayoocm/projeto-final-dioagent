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

!(image.png)
!(image-1.png)
!(image-2.png)
!(image-4.png)
!(image-5.png)
!(image-6.png)
!(image-7.png)
