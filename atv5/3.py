from pyscipopt import Model, SCIP_PARAMSETTING

if __name__ == "__main__":

    m = int(input())

    a = []
    for i in range(m):
        a.append(list(map(float, input().split())))

    model = Model("Atividade_5.3")

    # Definindo as variáveis de decisão
    x1 = model.addVar(vtype="C", lb=0, name="x1")
    x2 = model.addVar(vtype="C", lb=0, name="x2")
    x3 = model.addVar(vtype="I", lb=0, name="x3")

    # Função objetivo
    model.setObjective(10*x1 + 5*x2 + x3, sense="maximize")

    # Restrições
    for i in range(m):
        model.addCons(a[i][0]*x1 + a[i][1]*x2 + a[i][2]*x3 <= 0, name="Restricao_" + str(i + 1))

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
