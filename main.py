from abc import ABC, abstractmethod

class BaseCharacter(ABC):

    def __init__(self, base_hp):
        self.__base_hp = base_hp

    @property
    def base_hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        return self.base_hp + other.base_hp

class MagicalStance:

    def attack_enemy(self):
        return 150.0

class Warrior(BaseCharacter):

    def __init__(self, base_hp, strength):
        super().__init__(base_hp)
        self.strength = strength

    def attack_enemy(self):
        return self.strength * 2.5

class Spellblade(Warrior, MagicalStance):

    def __init__(self, base_hp, strength):
        super().__init__(base_hp, strength)

    def attack_enemy(self):
        physical_damage = Warrior.attack_enemy(self)
        magic_damage = MagicalStance.attack_enemy(self)

        return physical_damage + magic_damage

class VolcanoZone:

    def activate_buff(self, character):
        print("Volcano Zone activated!")
        print(f"{character.__class__.__name__} receives Fire Buff (+50 Damage)")

def apply_battleground_effect(environment, character):
    environment.activate_buff(character)


current_hero = None

while True:

    print("\n===== RPG CHARACTER SYSTEM =====")
    print("1. Create Spellblade")
    print("2. Battle")
    print("3. Exit")

    choice = input("Choose: ").strip()

    match choice:

  
        case "1":

            try:
                hp = int(input("Enter HP: "))
                strength = int(input("Enter Strength: "))

                if hp <= 0 or strength <= 0:
                    print("HP and Strength must be greater than 0.")
                    continue

                current_hero = Spellblade(hp, strength)

                print("\nSpellblade created successfully!")

                total_hp = current_hero + current_hero

                print(f"Combined HP: {total_hp}")

                print("\nMRO Order:")
                for cls in Spellblade.__mro__:
                    print(cls.__name__)

            except ValueError:
                print("Invalid input!")

      
        case "2":

            if current_hero is None:
                print("Please create a hero first!")
                continue

            damage = current_hero.attack_enemy()

            print("\n=== BATTLE RESULT ===")
            print(f"Total Damage: {damage}")

            volcano = VolcanoZone()

            print("\n=== ENVIRONMENT EFFECT ===")
            apply_battleground_effect(
                volcano,
                current_hero
            )

        case "3":
            print("Goodbye!")
            break

        case _:
            print("Invalid choice!")