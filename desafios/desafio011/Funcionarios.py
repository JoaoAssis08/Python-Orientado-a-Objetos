from abc import ABC, abstractmethod
from rich import print
from rich.panel import Panel

class Funcionario(ABC):
    def __init__(self, nome):
        self.nome = nome
        self.sal_bruto = 0
        self.salario = 0
        self.sal_min = 1612
        self.inss = 7.5

    @abstractmethod
    def calc_sal(self):
        pass

    def analisar_sal(self):
        vezes_salario = self.salario / self.sal_min
        mensagem = f"O salário de [blue]{self.nome}[/] [magenta]({self.__class__.__name__})[/] é de [green]R${self.salario:.2f}[/] e corresponde a [yellow]{vezes_salario:.1f} salarios minimos[/]"
        painel = Panel(mensagem, title="Análise de Salário", width=80)
        return(painel)

class FuncionarioHorista(Funcionario):
    def __init__(self, nome, valor_hora, horas_trab):
        super().__init__(nome)
        self.valor_hora = valor_hora
        self.horas_trab = horas_trab

    def calc_sal(self):
        self.sal_bruto = self.valor_hora * self.horas_trab
        desconto_inss = self.sal_bruto * self.inss / 100
        self.salario = self.sal_bruto - desconto_inss


class FuncionarioMensalista(Funcionario):
    def __init__(self, nome, sal_bruto):
        super().__init__(nome)
        self.sal_bruto = sal_bruto
    
    def calc_sal(self):
        desconto_inss = self.sal_bruto * self.inss / 100
        self.salario = self.sal_bruto - desconto_inss
