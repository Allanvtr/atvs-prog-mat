from pyscipopt import Model

if __name__ == "__main__":

    a1, a2, a3 = map(float, input().split())

    model = Model("Atividade_5.1")

    # Definindo as variáveis de decisão
    x1 = model.addVar(vtype="C", lb=0, name="x1")
    x2 = model.addVar(vtype="C", lb=0, name="x2")
    x3 = model.addVar(vtype="I", lb=0, name="x3")

    # Função objetivo
    model.setObjective(1.1*x1 + 1.2*x2 + 1.3*x3, sense="maximize")

    # Restrições
    model.addCons(a1*x1 + a2*x2 + a3*x3 <= 12, name="Restricao_1")
    model.addCons(x1 <= 10, name="Restricao_2")
    model.addCons(x2 <= 10, name="Restricao_3")
    model.addCons(x3 <= 10, name="Restricao_4")

    # Esconde os logs
    model.hideOutput()

    # Realiza o cálculo
    model.optimize()

    status = model.getStatus()

    if status == "infeasible":
        print("INFACTÍVEL")
    else:
        resultado = model.getObjVal()

        print(round(resultado, 2))
