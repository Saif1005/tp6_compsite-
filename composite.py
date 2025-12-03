

from abc import ABC, abstractmethod
import pandas as pd
import numpy as np

# ============================================
# Exercice 1 & 2 : Arbre de fichiers (Composite)
# ============================================

class FileSystemComponent(ABC):
    """Composant abstrait pour fichier/dossier."""

    def __init__(self, name):
        self.name = name

    @abstractmethod
    def display(self, indent=0):
        """Afficher la structure avec indentation."""
        pass

    def get_size(self):
        """Taille par défaut (0 pour les composites sans implémentation)."""
        return 0


class File(FileSystemComponent):
    """Feuille : représente un fichier."""

    def __init__(self, name, size=0):
        super().__init__(name)
        self.size = size  # taille en Ko

    def display(self, indent=0):
        print(" " * indent + f"- File: {self.name} ({self.size} Ko)")

    def get_size(self):
        return self.size


class Directory(FileSystemComponent):
    """Composite : représente un dossier pouvant contenir des fichiers ou d'autres dossiers."""

    def __init__(self, name):
        super().__init__(name)
        self.children = []

    def add(self, component: FileSystemComponent):
        self.children.append(component)

    def remove(self, component: FileSystemComponent):
        self.children.remove(component)

    def display(self, indent=0):
        print(" " * indent + f"+ Directory: {self.name}")
        for child in self.children:
            child.display(indent + 2)

    def get_size(self):
        total = 0
        for child in self.children:
            total += child.get_size()
        return total


# ==== Tests Exercice 1 ====
print("=== Exercice 1 : Affichage de l'arbre de fichiers ===")
root = Directory("root")
docs = Directory("documents")
pics = Directory("images")

docs.add(File("cv.pdf", 120))
docs.add(File("memoire.docx", 2048))
pics.add(File("photo.png", 512))

root.add(docs)
root.add(pics)

root.display()

# ==== Tests Exercice 2 ====
print("\n=== Exercice 2 : Calcul de taille totale ===")
root2 = Directory("root")
root2.add(File("a.txt", 10))
root2.add(File("b.txt", 20))

sub = Directory("sub")
sub.add(File("c.txt", 30))

root2.add(sub)

root2.display()
print("Taille totale :", root2.get_size(), "Ko")


# ============================================
# Exercice 3 : Composite pour opérations mathématiques
# ============================================

class Expression(ABC):
    """Composant abstrait pour les expressions mathématiques."""

    @abstractmethod
    def evaluate(self):
        pass


class Number(Expression):
    """Feuille : nombre simple."""

    def __init__(self, value):
        self.value = value

    def evaluate(self):
        return self.value


class Add(Expression):
    """Composite : addition."""

    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def evaluate(self):
        return self.left.evaluate() + self.right.evaluate()


class Multiply(Expression):
    """Composite : multiplication."""

    def __init__(self, left: Expression, right: Expression):
        self.left = left
        self.right = right

    def evaluate(self):
        return self.left.evaluate() * self.right.evaluate()


# ==== Test Exercice 3 ====
print("\n=== Exercice 3 : Expression mathématique ===")
# 3 + (5 × 2)
expr = Add(Number(3), Multiply(Number(5), Number(2)))
print("Résultat =", expr.evaluate())


# ============================================
# Exercice 4 : Arborescence de transformations de données
# ============================================

class DataNode(ABC):
    """Composant abstrait pour une transformation de données."""

    @abstractmethod
    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        pass


class Operation(DataNode):
    """Feuille : représente une transformation simple."""

    def __init__(self, name, func):
        self.name = name
        self.func = func  # fonction: DataFrame -> DataFrame

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        print(f"==> Application de l'opération : {self.name}")
        result = self.func(df)
        print(result)
        return result


class Pipeline(DataNode):
    """Composite : pipeline contenant plusieurs opérations."""

    def __init__(self, name):
        self.name = name
        self.children: list[DataNode] = []

    def add(self, node: DataNode):
        self.children.append(node)

    def transform(self, df: pd.DataFrame) -> pd.DataFrame:
        print(f"\n=== Pipeline : {self.name} ===")
        current_df = df.copy()
        for child in self.children:
            current_df = child.transform(current_df)
        print("\nRésultat final du pipeline :")
        print(current_df)
        return current_df


# ==== Test Exercice 4 ====
print("\n=== Exercice 4 : Pipeline de transformations de données ===")
data = pd.DataFrame({"x": [1, 2, 3, np.nan], "y": [2, 4, 6, 8]})

pipe = Pipeline("Main Pipeline")
pipe.add(Operation("Suppression NaN", lambda df: df.dropna()))
pipe.add(Operation("Normalisation", lambda df: (df - df.mean()) / df.std()))
pipe.add(Operation("Carré de x", lambda df: df.assign(x2=df["x"] ** 2)))

result = pipe.transform(data)
