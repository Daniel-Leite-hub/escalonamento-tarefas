"""Simulação da questão 4 da 1ª Avaliação de Sistemas Operacionais."""

from collections import deque
from dataclasses import dataclass


@dataclass(frozen=True)
class Tarefa:
    numero: int
    ingresso: int
    duracao: int
    prioridade: int


# Edite estes dados para testar outro cenário.
TAREFAS = [
    Tarefa(numero=1, ingresso=5, duracao=10, prioridade=4),
    Tarefa(numero=2, ingresso=15, duracao=30, prioridade=2),
    Tarefa(numero=3, ingresso=10, duracao=20, prioridade=1),
    Tarefa(numero=4, ingresso=0, duracao=40, prioridade=3),
]
QUANTUM = 15
CUSTO_TROCA = 4


def registrar(linha, inicio, fim, rotulo):
    """Junta intervalos contíguos com o mesmo rótulo."""
    if linha:
        inicio_anterior, fim_anterior, rotulo_anterior = linha[-1]
        if fim_anterior == inicio and rotulo_anterior == rotulo:
            linha[-1] = (inicio_anterior, fim, rotulo)
            return
    linha.append((inicio, fim, rotulo))


def chave_srtf(tarefa, restante):
    return restante[tarefa.numero], tarefa.numero


def chave_prioridade(tarefa, _restante):
    # min() escolhe o menor valor. O sinal negativo favorece a maior prioridade.
    return -tarefa.prioridade, tarefa.numero


def simular_preemptivo(tarefas, chave):
    """SRTF e prioridade usam o mesmo relógio e critérios de escolha diferentes."""
    tempo = 0
    restante = {t.numero: t.duracao for t in tarefas}
    fim = {}
    linha = []

    while len(fim) < len(tarefas):
        prontas = [
            t for t in tarefas
            if t.ingresso <= tempo and restante[t.numero] > 0
        ]
        if not prontas:
            registrar(linha, tempo, tempo + 1, "ociosa")
            tempo += 1
            continue

        tarefa = min(prontas, key=lambda t: chave(t, restante))
        registrar(linha, tempo, tempo + 1, f"t{tarefa.numero}")
        tempo += 1
        restante[tarefa.numero] -= 1

        if restante[tarefa.numero] == 0:
            fim[tarefa.numero] = tempo

    return linha, fim


def simular_rr(tarefas, quantum, custo_troca):
    tempo = 0
    restante = {t.numero: t.duracao for t in tarefas}
    chegadas = deque(sorted(tarefas, key=lambda t: (t.ingresso, t.numero)))
    fila = deque()
    anterior = None
    fim = {}
    linha = []

    def admitir_chegadas():
        while chegadas and chegadas[0].ingresso <= tempo:
            fila.append(chegadas.popleft())

    admitir_chegadas()
    while fila or chegadas:
        if not fila:
            proximo_ingresso = chegadas[0].ingresso
            registrar(linha, tempo, proximo_ingresso, "ociosa")
            tempo = proximo_ingresso
            anterior = None
            admitir_chegadas()

        tarefa = fila.popleft()
        if anterior is not None and anterior != tarefa and custo_troca > 0:
            registrar(linha, tempo, tempo + custo_troca, "troca")
            tempo += custo_troca
            admitir_chegadas()

        fatia = min(quantum, restante[tarefa.numero])
        registrar(linha, tempo, tempo + fatia, f"t{tarefa.numero}")
        tempo += fatia
        restante[tarefa.numero] -= fatia

        # Quem chegou até o fim da fatia entra antes da tarefa que perdeu a vez.
        admitir_chegadas()
        if restante[tarefa.numero] == 0:
            fim[tarefa.numero] = tempo
        else:
            fila.append(tarefa)
        anterior = tarefa

    return linha, fim


def mostrar_resultado(nome, tarefas, linha, fim):
    print(f"\n{nome}")
    print(f"{'Tarefa':<8}{'Fim':>8}{'Vida':>8}{'Espera':>8}")
    total_vida = 0
    total_espera = 0

    for tarefa in sorted(tarefas, key=lambda t: t.numero):
        vida = fim[tarefa.numero] - tarefa.ingresso
        espera = vida - tarefa.duracao
        total_vida += vida
        total_espera += espera
        print(f"t{tarefa.numero:<7}{fim[tarefa.numero]:>8}{vida:>8}{espera:>8}")

    media_vida = total_vida / len(tarefas)
    media_espera = total_espera / len(tarefas)
    print(f"Vida média: {media_vida:.2f} u.t.".replace(".", ",", 1))
    print(f"Espera média: {media_espera:.2f} u.t.".replace(".", ",", 1))
    print("Sequência em intervalos [início, fim):")
    print("  ".join(
        f"{rotulo}[{inicio},{termino})" for inicio, termino, rotulo in linha
    ))


def main():
    for tarefa in TAREFAS:
        dados = (tarefa.numero, tarefa.ingresso, tarefa.duracao, tarefa.prioridade)
        if not all(isinstance(valor, int) for valor in dados):
            raise ValueError("Use apenas números inteiros nos dados das tarefas.")
    numeros = {t.numero for t in TAREFAS}
    if not TAREFAS or len(numeros) != len(TAREFAS):
        raise ValueError("Informe pelo menos uma tarefa e use números distintos.")
    if any(t.ingresso < 0 or t.duracao <= 0 for t in TAREFAS):
        raise ValueError("Use ingressos não negativos e durações positivas.")
    if not isinstance(QUANTUM, int) or not isinstance(CUSTO_TROCA, int):
        raise ValueError("Use valores inteiros para quantum e custo de troca.")
    if QUANTUM <= 0 or CUSTO_TROCA < 0:
        raise ValueError("Use quantum positivo e custo de troca não negativo.")

    politicas = [
        ("SRTF", simular_preemptivo(TAREFAS, chave_srtf)),
        ("Prioridade preemptiva", simular_preemptivo(TAREFAS, chave_prioridade)),
        ("Round Robin", simular_rr(TAREFAS, QUANTUM, CUSTO_TROCA)),
    ]
    for nome, (linha, fim) in politicas:
        mostrar_resultado(nome, TAREFAS, linha, fim)


if __name__ == "__main__":
    main()

