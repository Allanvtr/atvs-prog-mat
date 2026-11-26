from pyscipopt import Model, SCIP_PARAMSETTING

if __name__ == "__main__":

    n = int(input())
    m = int(input())
    tipos = input().split()
    c = list(map(float, input().split()))
    b = list(map(float, input().split()))

    a = []
    for i in range(m):
        a.append(list(map(float, input().split())))

    model = Model("Atividade_6.3")

    # Definindo as variáveis de decisão
    # R = contínua, Z = inteira, B = binária
    x = []
    for j in range(n):
        if tipos[j] == "R":
            x.append(model.addVar(vtype="C", lb=0, name="x" + str(j + 1)))
        elif tipos[j] == "Z":
            x.append(model.addVar(vtype="I", lb=0, name="x" + str(j + 1)))
        else:
            x.append(model.addVar(vtype="B", name="x" + str(j + 1)))

    # Função objetivo
    model.setObjective(sum(c[j]*x[j] for j in range(n)), sense="maximize")

    # Restrições
    for i in range(m):
        model.addCons(sum(a[i][j]*x[j] for j in range(n)) <= b[i], name="Restricao_" + str(i + 1))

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
