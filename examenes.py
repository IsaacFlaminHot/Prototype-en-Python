from abc import ABC
import copy

# Prototipo base

class ExamenPrototype(ABC):
    def __init__(self, clave, asignatura, docente, salon, grupo):
        self._clave = clave
        self._asignatura = asignatura
        self._docente = docente
        self._salon = salon
        self._grupo = grupo

    def clone(self):
            return copy.deepcopy(self)

    def cambiar_grupo(self, nuevo_grupo):
            self._grupo = nuevo_grupo

    def cambiar_docente(self, nuevo_docente):
            self._docente = nuevo_docente

    def mostrar(self):
            return f"""
            Materia: {self._asignatura}
            Clave: {self._clave}
            Docente: {self._docente}
            Salon: {self._salon}
            Grupo: {self._grupo}
            """

# Prototipo concreto

class ExamenPatrones(ExamenPrototype):
    pass

class ExamenBaseDatos(ExamenPrototype):
    pass

class ExamenRedes(ExamenPrototype):
    pass

class ExamenProgramacion(ExamenPrototype):
    pass

class ExamenCalculo(ExamenPrototype):
    pass

class ExamenFisica(ExamenPrototype):
    pass

class ExamenInteligenciaArtificial(ExamenPrototype):
    pass

class ExamenSistemasOperativos(ExamenPrototype):
    pass

