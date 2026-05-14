import time
from rich import print
from rich.table import Table
from datetime import datetime
#===================================

def ola():
    print('=========')
    print('==TESLA==')
    print('=========')
#===================================

class Tesla:
    def __init__(self,carga_atual=0,capacidade_bateria=100):
        self.carga_atual=carga_atual
        self.capacidade_bateria=capacidade_bateria
        self.pagamento_final=[]

    # ===================================
    def carregar(self):
        print('Carregar!')
        print('=========')
        print('Seja bem vindo ao ponto de recarga!')
        quant=int(input('Digite quanto deseja carregar:  '))
        # ===================================
        if quant>self.capacidade_bateria:
            print('================================================================')
            print('Capacidade atual é limitada em 100%, por favor tente novamente..')
            print('================================================================')
        # ===================================
        else:
            print('Carregando..')
            carga_final = self.carga_atual + quant
            if self.carga_atual+quant>self.capacidade_bateria:
                print(f" Não é possivel realizar este carregamento.. voce possue o total de {self.capacidade_bateria-self.carga_atual}")
            else:

                for c in range(self.carga_atual,carga_final,2):
                    print(f"{c+2}% -> ", end='')
                    time.sleep(0.2)
                self.carga_atual=self.carga_atual+quant
                print()
            # ===================================
                #calulo do valor em kwh>>
                valor=quant*3
            # ===================================
                dado={'carga_atual':self.carga_atual, 'quant':quant, 'valor_final':valor}
                self.pagamento_final.append(dado)
                print('----------------')
    # =============================
class Pagamento:
    def __init__(self,pagamento_atual):
        self.pagamento_atual=pagamento_atual
    def tabela(self):
        tabela=Table()
        agora = datetime.now()
        hora_atual = agora.hour
        #=============================
        if hora_atual<18:

            tabela.add_column('Carga Atual')
            tabela.add_column('Quantidade')
            tabela.add_column('Valor Final')
            for c in self.pagamento_atual:
                tabela.add_row(f"{str(c['carga_atual'])} %",
                               f" {str(c['quant'])} %",
                               f" {str(c['valor_final'])} R$",)

            print(tabela)
            print('-----------------------')
        elif hora_atual>=18 and hora_atual<=21:

            tabela.add_column('Carga Atual')
            tabela.add_column('Quantidade')
            tabela.add_column('Valor Final')
            tabela.add_column('Taxa/horario de pico')

            for c in self.pagamento_atual:
                #calculo por horario de pico>>
                taxa=c['valor_final']*1.2
                #==========================
                tabela.add_row(f"{str(c['carga_atual'])} %",
                               f" {str(c['quant'])} %",
                               f" {str(c['valor_final'])} R$",
                               f" {str(taxa)} R$ "),

            print(tabela)
            print('-----------------------')

  #=============================

g1=Tesla()
g2=Pagamento(g1.pagamento_final)
ola()
# =============================
while True:
    menu=input('1 - carregar\n'
               '2 - Sair\n'
               'R: ')
    if menu=='1':
        g1.carregar()
        g2.tabela()

    elif menu=='2':
        print('Ate mais!')
        break
