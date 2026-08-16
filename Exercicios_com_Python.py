# ==============================================================================

#  PROBLEMA 1: VALOR POR HORA

# ==============================================================================

"""

Desafio:

Escreva um programa que retorna o valor da hora de um funcionário com base

no seu salário mensal e horas trabalhadas por mês.



Aplicação do Método dos 5Q's:



1. Quais são os dados de entrada necessários?

   - Salário mensal.

   - Horas trabalhadas por mês.



2. O que devo fazer com estes dados?

   - Usá-los para calcular o valor/hora que um funcionário recebe através

     do cálculo: (salário mensal) / (horas trabalhadas).



3. Quais são as restrições deste problema?

   - Os valores devem ser entregues somente em formato de salário por hora.



4. Qual é o resultado esperado?

   - O valor da hora que um funcionário recebe.



5. Qual é a sequência de passos a ser feita para chegar ao resultado?

   - Receber salário mensal.

   - Receber quantidade de horas trabalhadas.

   - Calcular: valor hora = salario mensal / quantidade de horas trabalhadas.

   - Exibir valor hora.

"""



# ==============================================================================

# RESOLUÇÃO DO PROBLEMA EM CÓDIGO

# ==============================================================================



salario_mensal = input('Qual é seu o seu salário mensal: ')
horas_trabalhadas = input('quantas horas trabalhadas por mes: ')
valor_hora = float(salario_mensal) / int(horas_trabalhadas)
print(valor_hora) 

