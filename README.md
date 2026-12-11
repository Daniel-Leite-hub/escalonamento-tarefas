# Escalonamento de tarefas

Simulador em Python para a 2ª Avaliação de Sistemas Operacionais. Compara três políticas de escalonamento em um processador usando os dados da questão 4 da 1ª Avaliação.

- **SRTF (Shortest Remaining Time First)** escolhe a tarefa pronta com o menor tempo restante.
- **Prioridade preemptiva** escolhe a tarefa pronta de maior prioridade e pode interromper a execução atual.
- **Round Robin (RR)** usa uma fila FIFO e dá a cada tarefa até um quantum de execução por vez.

## Como executar

Com Python 3 instalado, abra o terminal na pasta do projeto e execute o comando abaixo.

```bash
python escalonamento.py
```

O programa usa a biblioteca padrão do Python. A saída mostra a conclusão, o tempo de vida e o tempo de espera de cada tarefa, as médias e a sequência de execução. Os intervalos usam a notação `[início, fim)`, com o fim excluído.

## Dados da avaliação

| Tarefa | Ingresso (u.t.) | Duração de CPU (u.t.) | Prioridade |
|:--|--:|--:|--:|
| t1 | 5 | 10 | 4 |
| t2 | 15 | 30 | 2 |
| t3 | 10 | 20 | 1 |
| t4 | 0 | 40 | 3 |

As tarefas usam apenas CPU. Um valor maior indica maior prioridade. Em caso de empate no critério da política, prevalece a tarefa de menor número. No RR, a fila segue a ordem de ingresso, com desempate pelo menor número para chegadas simultâneas.

O RR usa quantum de 15 u.t. e cobra 4 u.t. por troca entre tarefas diferentes em sequência. A primeira tarefa começa sem custo. As chegadas no fim de uma fatia entram na fila antes de recolocar a tarefa que perdeu a vez. SRTF e prioridade preemptiva usam custo zero de troca.

## Resultados

| Política | Vida média (u.t.) | Espera média (u.t.) |
|:--|--:|--:|
| SRTF | 46,25 | 21,25 |
| Prioridade preemptiva | 53,75 | 28,75 |
| Round Robin | 84,00 | 59,00 |

**Tempo de vida** é o intervalo entre ingresso e conclusão. **Tempo de espera** é o tempo de vida menos a duração de CPU, pois as tarefas deste exercício só aguardam o processador.

No RR, t2 espera 69 u.t. Ao chegar ao instante 55, t2 está executando, t1 já terminou e t3 e t4 estão prontas.

## Como experimentar

Edite `TAREFAS`, `QUANTUM` ou `CUSTO_TROCA` no início de [escalonamento.py](escalonamento.py). Use números inteiros. Para ensaiar a demonstração, mude somente `QUANTUM` de 15 para 10 e execute novamente. Nesse cenário, as médias do RR passam para 83,00 u.t. de vida e 58,00 u.t. de espera.

## Apresentação

- [Roteiro em PDF](docs/roteiro-apresentacao.pdf) com cálculos por tarefa, demonstração e perguntas para ensaiar.
- [Slides em PowerPoint](docs/slides-escalonamento.pptx) com os gráficos de execução das três políticas.

