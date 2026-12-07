class Termostato:
    def __init__(self, temperatura = 24):
        self.temperatura = temperatura

    @property
    def temperatura(self):
        return self.__temperatura

    @temperatura.setter
    def temperatura(self, temp = 24):
        if temp % 0.5 != 0:
            raise ValueError("Numero Invalido!")
        elif temp < 16:
            temp = 16
            self.__temperatura = temp
        elif temp > 30:
            temp = 30
            self.__temperatura = temp
        else:
            self.__temperatura = temp
    
    @property
    def ftemperatura(self):
        return f"{self.__temperatura}°C"