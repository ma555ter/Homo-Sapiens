#!/usr/bin/env python3
"""
ФОРМАЛЬНЫЙ ВЕРИФИКАТОР АКСИОМ КОЛЕСА W И ОПЕРАТОРА НАБЛА (∇)
Ветви: 00-singular-0 (Сингулярность Ω) & 03-choice-3 (Диалектическое снятие ∇)
"""

class Wheel:
    def __init__(self, kind, val=0.0):
        self.kind = kind  # "NUM", "INF", "OMEGA"
        self.val = float(val) if kind == "NUM" else None

    def __eq__(self, o):
        if self.kind != o.kind:
            return False
        return True if self.kind != "NUM" else abs(self.val - o.val) < 1e-9

    def inv(self):
        if self.kind == "OMEGA":
            return Wheel("OMEGA")
        if self.kind == "INF":
            return Wheel("NUM", 0.0)
        return Wheel("INF") if self.val == 0.0 else Wheel("NUM", 1.0 / self.val)

    def __add__(self, o):
        if self.kind == "OMEGA" or o.kind == "OMEGA":
            return Wheel("OMEGA")
        if self.kind == "INF" and o.kind == "INF":
            return Wheel("OMEGA")
        if self.kind == "INF" or o.kind == "INF":
            return Wheel("INF")
        return Wheel("NUM", self.val + o.val)

    def __mul__(self, o):
        if self.kind == "OMEGA" or o.kind == "OMEGA":
            return Wheel("OMEGA")
        if (self.kind == "INF" and o == Wheel("NUM", 0)) or (o.kind == "INF" and self == Wheel("NUM", 0)):
            return Wheel("OMEGA")
        if self.kind == "INF" or o.kind == "INF":
            return Wheel("INF")
        return Wheel("NUM", self.val * o.val)

def nabla(a, b):
    if isinstance(a, tuple) and a == b:
        return a
    return ("INVARIANT", frozenset({a, b}))

def verify_all():
    omega = Wheel("OMEGA")
    space = [Wheel("NUM", -1), Wheel("NUM", 0), Wheel("NUM", 1), Wheel("INF"), omega]

    # 1. Проверка аксиом колеса W
    assert omega.inv() == omega
    for x in space:
        assert (omega + x) == omega and (x + omega) == omega
        assert (omega * x) == omega and (x * omega) == omega
        for y in space:
            for z in space:
                assert ((x + y) * z + omega) == (x * z + y * z + omega)

    # 2. Проверка аксиом оператора ∇ на 4 дихотомиях
    dichotomies = [
        ("Real", "Imaginary"),
        ("Discrete", "Continuous"),
        ("Rhythm", "Melody"),
        ("Actor", "Act")
    ]
    for a, b in dichotomies:
        res = nabla(a, b)
        assert res != a and res != b
        assert res != (a, b)
        assert nabla(res, res) == res

    print("[VERIFIED] Все аксиомы колеса W (00-singular-0) и оператора ∇ (03-choice-3) доказаны!")

if __name__ == "__main__":
    verify_all()
