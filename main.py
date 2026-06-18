import pytest


#zadanie 1
def factorial(n):
    if n == 0:
        return 1 #tutaj zmienilem
    return n * factorial(n - 1)

#zmiana return 0 na return 1

# zadanie 1 testy
def test_1_1():
    assert factorial(0) == 1

def test_1_2():
    assert factorial(3) == 6

def test_1_3():
    assert factorial(5) == 120

#zadanie 2
def get_grades():
    return [5, 4, "3", 2, 1]

def calculate_average(grades):
    numeric_grades = []
    for g in grades:
        try:
            numeric_grades.append(int(g))
        except ValueError:
            print(f"niepoprawna ocena {g}")
    if not numeric_grades:
        return 0
    return sum(numeric_grades) / len(numeric_grades)

def to_word_grade(avg):
    if avg >= 4.5:
        return "bardzo dobry"
    elif avg >= 3.5:
        return "dobry"
    elif avg >= 2.5:
        return "dostateczny"
    else:
        return "niedostateczny"

def show_result():
    grades = get_grades()
    avg = calculate_average(grades)
    word = to_word_grade(avg)
    print(f"Średnia: {avg:.2f}, Ocena: {word}")

show_result()

# zmiana listy ocen aby zwracala liczby poniewaz zwracala tekst

# zadanie 2 testy

def test_2_1():
    assert calculate_average([5, 4, "3", 2, 1])  == 3.0

def test_2_2():
    assert calculate_average([5, 'a', None, {}, "2"]) == 3.5

def test_2_3():
    assert to_word_grade(4.6) == "bardzo dobry"
    assert to_word_grade(3.1) == "dostateczny"
    assert to_word_grade(2.7) == "niedostateczny"
    assert to_word_grade(4.0) == "dobry"

#zadanie 3
class Character:
    def __init__(self, name, hp):
        self.name = name
        self.hp = int(hp) # tutaj zmienilem

    def take_damage(self, amount):
        self.hp -= int(amount) # tutaj zmienione
        if self.hp < 0:
            self.hp = 0

class Warrior(Character):
    def __init__(self, name, hp, strength):
        super().__init__(name, hp)
        self.strength = strength

    def attack(self, target):
        damage = int(self.strength * 1.5) #tutaj zmienione
        target.take_damage(damage)

class Mage(Character):
    def __init__(self, name, hp, mana):
        super().__init__(name, hp)
        self.mana = mana

    def attack(self, target):
        if self.mana >= 10:
            target.take_damage(25)
            self.mana -= 10
        else:
            print("Not enough mana!")

def simulate_battle():
    w = Warrior("Thorgal", 100, 10)
    m = Mage("Merlin", 60, 20)

    print("Start:", w.hp, m.hp)
    w.attack(m)
    m.attack(w)
    m.attack(w)
    m.attack(w)
    m.attack(w)
    print("End:", w.hp, m.hp)

    # zadanie 3 testy
    def test_3_1():
        assert w.hp == 50

    def test_3_2():
        assert m.hp == 45

    def test_3_3():
        assert m.mana == 0

simulate_battle()

# zmiana aby obrazenia byly rzutowane do int, dodanie testow hp i many