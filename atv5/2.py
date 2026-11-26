from pyscipopt import Model, SCIP_PARAMSETTING

if __name__ == "__main__":

    a11, a12, a13 = map(float, input().split())
    a21, a22, a23 = map(float, input().split())

    model = Model("Atividade_5.2")

    # Definindo as variáveis de decisão
    x1 = model.addVar(vtype="C", lb=0, name="x1")
    x2 = model.addVar(vtype="C", lb=0, name="x2")
    x3 = model.addVar(vtype="I", lb=0, name="x3")

    # Função objetivo
    model.setObjective(x1 - 0.99*x2 + 1.01*x3, sense="maximize")

    # Restrições
    model.addCons(a11*x1 + a12*x2 + a13*x3 <= 8, name="Restricao_1")
    model.addCons(a21*x1 + a22*x2 + a23*x3 >= 1, name="Restricao_2")

    # Esconde os logs
    model.hideOutput()

    # Desliga o presolve para o solver distinguir infactível de ilimitado
    model.setPresolve(SCIP_PARAMSETTING.OFF)

    # Realiza o cálculo
    model.optimize()

    status = model.getStatus()

    if status == "infeasible":
        print("INFACTÍVEL")
    elif status == "unbounded":
        print("ILIMITADO")
    else:
        resultado = model.getObjVal()

        print(round(resultado, 2))
