from carta import Carta
import random

class Mazo:
    def __init__(self, nombre):
        self.nombre = nombre
        self._cartas = self._crear_mazo()
                
    def _crear_mazo(self):
        cartas = []
        for palo in Carta.PALOS:
            for valor in range(1, 13):
                cartas.append(Carta(valor,palo))
        return cartas
    
    @property
    def nombre(self):
        return self._nombre
    
    @nombre.setter
    def nombre(self, nombre):
        if not isinstance (nombre, str):
            raise TypeError ("Debe ser una cadeana de texto")
        self._nombre = nombre
        
        
    def barajar(self):
        random.shuffle(self._cartas)
        
    def robar(self):
        if len(self._cartas )== 0:
            raise ValueError("El mazo esta vacio")
        carta_robada = self._cartas.pop()
        return carta_robada
    
    
    def __str__(self):
        cadena = f"Mazo: {self.nombre}\n"
        for c in self._cartas:
            cadena = cadena + str(c) + "\n"
        return cadena
    
    def __len__(self):
        return len(self._cartas)

    def __iter__(self):
        return iter(self._cartas)

    def __contains__(self, carta):
        return carta in self._cartas