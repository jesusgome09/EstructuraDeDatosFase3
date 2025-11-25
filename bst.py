class Nodo:
    def __init__(self, valor):
        self.valor = valor
        self.izq = None
        self.der = None

    def to_dict(self):
        return {
            "valor": self.valor,
            "izq": self.izq.to_dict() if self.izq else None,
            "der": self.der.to_dict() if self.der else None
        }


class ArbolBST:
    def __init__(self):
        self.raiz = None

    def insertar(self, valor):
        try:
            valor = int(valor)
        except:
            raise ValueError("Debes ingresar un número entero")

        self.raiz = self._insertar_rec(self.raiz, valor, 1)

    def _insertar_rec(self, nodo, valor, nivel):
        if nivel > 4:
            raise Exception("No se permiten más de 4 niveles")

        if nodo is None:
            return Nodo(valor)

        if valor < nodo.valor:
            nodo.izq = self._insertar_rec(nodo.izq, valor, nivel+1)
        elif valor > nodo.valor:
            nodo.der = self._insertar_rec(nodo.der, valor, nivel+1)
        else:
            raise Exception("Ese nodo ya existe")

        return nodo

    def buscar(self, valor):
        try:
            valor = int(valor)
        except:
            raise ValueError("Ingresa un número entero")

        return self._buscar(self.raiz, valor)

    def _buscar(self, nodo, valor):
        if nodo is None:
            return False
        if nodo.valor == valor:
            return True
        if valor < nodo.valor:
            return self._buscar(nodo.izq, valor)
        return self._buscar(nodo.der, valor)

    def preorden(self):
        r = []
        self._pre(self.raiz, r)
        return r

    def _pre(self, nodo, r):
        if nodo:
            r.append(nodo.valor)
            self._pre(nodo.izq, r)
            self._pre(nodo.der, r)

    def inorden(self):
        r = []
        self._in(self.raiz, r)
        return r

    def _in(self, nodo, r):
        if nodo:
            self._in(nodo.izq, r)
            r.append(nodo.valor)
            self._in(nodo.der, r)

    def posorden(self):
        r = []
        self._pos(self.raiz, r)
        return r

    def _pos(self, nodo, r):
        if nodo:
            self._pos(nodo.izq, r)
            self._pos(nodo.der, r)
            r.append(nodo.valor)

    def to_dict(self):
        return self.raiz.to_dict() if self.raiz else {}
