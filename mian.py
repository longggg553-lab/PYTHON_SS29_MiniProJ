from abc import ABC, abstractmethod

class BaseCharacter(ABC):
    def __init__(self, hp):
        self.__base_hp = hp

    @property
    def hp(self):
        return self.__base_hp

    @abstractmethod
    def attack_enemy(self):
        pass

    def __add__(self, other):
        return self.hp + other.hp

class Warrior(BaseCharacter):
    def __init__(self, hp, strength):
        super().__init__(hp)
        self.strength = strength

    def attack_enemy(self):
        return self.strength * 2.5

class MagicalStance:
    def attack_enemy(self):
        return 150.0

class Spellblade(Warrior, MagicalStance):
    def __init__(self, hp, strength):
        super().__init__(hp, strength)

    def attack_enemy(self):
        physical_damage = Warrior.attack_enemy(self)
        magic_damage = MagicalStance.attack_enemy(self)
        return physical_damage + magic_damage

class VolcanoZone:
    def activate_buff(self, character):
        print("[Volcano Zone Effect]: Sức nóng dung nham kích hoạt! Gia tăng +20% sát thương cho Warrior!")

def apply_battleground_effect(environment, character):
    environment.activate_buff(character)

current_hero = None

while True:
    print("\n===== RPG GAME CORE MENU =====")
    print("1. Khởi tạo Ma kiếm sĩ Spellblade & Xem cấu trúc MRO")
    print("2. Ra chiến trận công & kích hoạt chiến trường (Duck Typing)")
    print("0. Thoát")
    
    choice = input("Chọn chức năng (0-2): ")

    match choice :
        case "1":
            print("\n--- KHỞI TẠO MA KIẾM SĨ SPELLBLADE ---")

            try:
                hp = int(input("Nhập lượng máu cơ bản (HP): "))
                strength = int(input("Nhập chỉ số sức mạnh (Strength): "))
            except:
                print("Dữ liệu không hợp lệ!")
                continue

            current_hero = Spellblade(hp, strength)

            print("\n[Thành công]: Khởi tạo nhân vật Spellblade thành công!")

            print("\n[MRO Architecture]:")
            for cls in Spellblade.__mro__:
                print(cls.__name__, end=" -> ")
            print()

            total_hp = current_hero + current_hero

            print(f"\n[Overloading __add__]: Tổng HP tích lũy khi gộp đội hình: {total_hp}")

        case "2":
            print("\n--- THIẾT KẾ GIAO TRANH & DUCK TYPING ---")

            if current_hero is None:
                print("Vui lòng khởi tạo nhân vật trước!")
                continue

            damage = current_hero.attack_enemy()

            print(f"[Đa hình] Spellblade tung đòn và xuất gây tổng sát thương: {damage} DMG")

            volcano = VolcanoZone()

            apply_battleground_effect(volcano, current_hero)

        case "0":
            print("Tạm biệt!")
            break

        case"_":
            print("Lựa chọn không hợp lệ!")