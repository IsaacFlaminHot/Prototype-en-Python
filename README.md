# TECNOLÓGICO NACIONAL DE MÉXICO  
## INSTITUTO TECNOLÓGICO DE TIJUANA  

### SUBDIRECCIÓN ACADÉMICA  
### DEPARTAMENTO DE SISTEMAS Y COMPUTACIÓN  

---

**SEMESTRE:** Enero - Julio 2026  
**CARRERA:** Ingeniería en Sistemas Computacionales  
**MATERIA:** Patrones de Diseño  
**UNIDAD A EVALUAR:** Unidad 2  

---

**Alumno:** Jair Isaac Perez Ricardez  
**Matrícula:** 21211920  

---

# 📝 Sistema de Generación de Exámenes - Patrón Prototipo

Este proyecto implementa el **Patrón de Diseño Prototipo (Prototype)** en Python para resolver la creación eficiente de exámenes escolares. 

En instituciones educativas, un mismo docente suele impartir la misma materia a distintos grupos. En lugar de instanciar un examen desde cero para cada grupo (lo cual puede ser costoso a nivel de recursos, como consultas a bases de datos), este sistema crea un "molde" base (prototipo) y genera **clones exactos** a los cuales solo se les modifica el atributo necesario (en este caso, el grupo).

## 📌 Características Principales

* **Clonación Profunda (`deepcopy`):** Garantiza que los nuevos exámenes sean objetos 100% independientes en la memoria, protegiendo los datos originales.
* **Encapsulamiento:** Uso de atributos protegidos (ej. `_grupo`) modificables únicamente a través de métodos oficiales (Setters como `cambiar_grupo()`).
* **Herencia:** Una interfaz base abstracta de la cual derivan 8 tipos de exámenes concretos.
* **Gestor de Prototipos (Factory):** Un registro centralizado que almacena los moldes originales y se encarga de despachar los clones al cliente.

---

## 🏗️ Diagrama de Clases (UML)

La arquitectura del proyecto sigue estrictamente la estructura del Patrón Prototipo, incluyendo un Gestor (Factory) para administrar los clones:

```mermaid
classDiagram
direction TB
    class ExamenPrototype {
	    -_clave : str
	    -_asignatura : str
	    -_docente : str
	    -_salon : str
	    -_grupo : str
	    +clone() ExamenPrototype
	    +cambiar_grupo(nuevo_grupo: str)
	    +mostrar() str
    }
	<<abstract>> ExamenPrototype

    ExamenPrototype <|-- ExamenPatrones : Extends
    ExamenPrototype <|-- ExamenBaseDatos : Extends
    ExamenPrototype <|-- ExamenRedes : Extends
    ExamenPrototype <|-- ExamenProgramacion : Extends
    ExamenPrototype <|-- ExamenCalculo : Extends
    ExamenPrototype <|-- ExamenFisica : Extends
    ExamenPrototype <|-- ExamenInteligenciaArtificial : Extends
    ExamenPrototype <|-- ExamenSistemasOperativos : Extends
```

---

## 💻 Código Fuente de la Implementación

```python
import copy
from abc import ABC

# ==========================================
# 1. CLASE ABSTRACTA (IPrototype)
# ==========================================

class ExamenPrototype(ABC):
    """
    Clase abstracta que define el contrato para todos los prototipos de exámenes.
    """
    def __init__(self, clave, asignatura, docente, salon, grupo):
        self._clave = clave
        self._asignatura = asignatura
        self._docente = docente
        self._salon = salon
        self._grupo = grupo

    def clone(self):
        """Crea y devuelve una copia profunda del objeto actual."""
        return copy.deepcopy(self)

    def cambiar_grupo(self, nuevo_grupo):
        """Setter para modificar el grupo del examen clonado (respeta encapsulamiento)."""
        self._grupo = nuevo_grupo

    def mostrar(self):
        return f"""
        -----------------------------------
        Materia: {self._asignatura}
        Clave: {self._clave}
        Docente: {self._docente}
        Salón: {self._salon}
        Grupo: {self._grupo}
        -----------------------------------"""

# ==========================================
# 2. PROTOTIPOS CONCRETOS
# ==========================================

class ExamenPatrones(ExamenPrototype): pass
class ExamenBaseDatos(ExamenPrototype): pass
class ExamenRedes(ExamenPrototype): pass
class ExamenProgramacion(ExamenPrototype): pass
class ExamenCalculo(ExamenPrototype): pass
class ExamenFisica(ExamenPrototype): pass
class ExamenInteligenciaArtificial(ExamenPrototype): pass
class ExamenSistemasOperativos(ExamenPrototype): pass

# ==========================================
# 3. GESTOR DE PROTOTIPOS (Factory)
# ==========================================

class ExamenFactory:
    """Almacena los moldes base y proporciona clones al cliente."""
    def __init__(self):
        self._prototipos = {}

    def registrar(self, nombre, prototipo_base):
        self._prototipos[nombre] = prototipo_base

    def obtener_clon(self, nombre):
        if nombre in self._prototipos:
            return self._prototipos[nombre].clone()
        raise ValueError(f"Prototipo '{nombre}' no encontrado.")

# ==========================================
# 4. EJECUCIÓN DEL CLIENTE
# ==========================================

if __name__ == "__main__":
    fabrica = ExamenFactory()

    # 1. Registrar moldes (Todos son Grupo 'A' por defecto)
    fabrica.registrar("Patrones", ExamenPatrones("SCD-101", "Patrones de Diseño", "Mtra. Gonzalez", "A1", "A"))
    fabrica.registrar("BD", ExamenBaseDatos("SCD-102", "Bases de Datos", "Mtra. Garcia", "B3", "A"))
    fabrica.registrar("Calculo", ExamenCalculo("SCD-105", "Calculo", "Dr. Perez", "D1", "A"))

    # 2. El Cliente solicita clones a la fábrica y los personaliza
    examen_patrones_b = fabrica.obtener_clon("Patrones")
    examen_patrones_b.cambiar_grupo("B")

    examen_calculo_z = fabrica.obtener_clon("Calculo")
    examen_calculo_z.cambiar_grupo("Z")

    # 3. Mostrar resultados finales
    resultados = [
        fabrica.obtener_clon("Patrones"), # Original grupo A (se pide un clon intacto)
        examen_patrones_b,
        examen_calculo_z
    ]

    print("\\n--- Exámenes Generados ---")
    for ex in resultados:
        print(ex.mostrar())
```

---

## 🚀 Cómo ejecutarlo

Asegúrate de tener Python 3 instalado en tu sistema. Para correr el script, ejecuta el siguiente comando en tu terminal:

```bash
python nombre_del_archivo.py
```

## Conclusión

Es muy interesante ver como con este metodo uno puede crear objetos tan facilmente, y poder hacer cambios especificamente, en esta practica aprendi a utilizar bien deepcopy, sobretodo para poder hacer buen uso del metodo clonación, entendiendo perfectamente como actua este comportamiento de clonación, y por que es necesario hacer uso tambien del setter.