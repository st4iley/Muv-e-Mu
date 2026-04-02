#Stanley Lucca Bayeux Campos Rangel, St4iley 2026

import sympy as sp

##instruções: Para fazer o seu calculo coloque os valores das Variáveis que você tem na função "Calculusvalues", não coloque os Variáveis que você não tem, 
#coloque no print() o nome da função que faz a equação que você precisa, e na função da equação que você precisa procure por: "Result = sp.solve" e troque a letra que é o segundo caractere
# dentro do () coloque a letra da variavel que quer saber, se sinta livre para editar o código para fazer os calculos :)

# Variáveis
V0, V, a, d, d0, t,t0 = sp.symbols("V0 V a d d0 t t0")

##definição de valores:
def Calculusvalues():

    Values = {d:30, t:900 }
    return Values


#Equações:

def Torricelli():

    #equação
    TorricelliEquation = sp.Eq(V**2, V0**2 + 2*a*d)

    equationwithvalues = TorricelliEquation.subs(Calculusvalues())

    Result = sp.solve(equationwithvalues, d)
    return Result

def Distance():

    #equação
    DistanceEquation = sp.Eq(d, d0 + V0 * t + a*t**2/2)

    equationwithvalues = DistanceEquation.subs(Calculusvalues())

    Result = sp.solve(equationwithvalues, d)
    return Result

def VelocityMUV():

    #equação
    VelocityMUVEquation = sp.Eq(V,V0 + a*t)

    equationwithvalues = VelocityMUVEquation.subs(Calculusvalues())

    Result = sp.solve(equationwithvalues, V)
    return Result

def VelocityMU():

    #equação
    VelocityMUEquation = sp.Eq(V,d/t)

    equationwithvalues = VelocityMUEquation.subs(Calculusvalues())

    Result = sp.solve(equationwithvalues, V)
    return Result

print(VelocityMU())